#!/usr/bin/env python3
"""One-time: convert the 8 legacy reviewers (reviewers/<slug>/) into content/<slug>/course.js.

Unified course format (see README "Content format"):
  { slug, code, title, ref, kind: "course"|"drill", sheet: html,
    legacy: { key, fmt },                       # old localStorage save, for progress migration
    modules: [{ n, title, short, ref, goals[], lesson: html, formulas: html, items: [Item] }],
    finals:  [{ id: "A", items: [Item] }] }
  Item = { id, n, type: "mcq"|"id"|"ps", tag, q, ch[], cor, a, sol, fig, figw }
Math stays as written: raw \\( \\) / \\[ \\] (rendered by KaTeX in the app) or pre-rendered KaTeX HTML.
"""
import json, re, shutil, sys, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REV = ROOT / "reviewers"
OUT = ROOT / "content"


def grab_inline(path):
    s = path.read_text(encoding="utf8")
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', s, re.S)
    if m:
        return json.loads(m.group(1))
    i = s.index("const DATA = ") + len("const DATA = ")
    return json.JSONDecoder().raw_decode(s[i:])[0]


def write(slug, course):
    d = OUT / slug
    d.mkdir(parents=True, exist_ok=True)
    js = f'(window.CONTENT = window.CONTENT || {{}})["{slug}"] = ' + json.dumps(course, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (d / "course.js").write_text(js, encoding="utf8")
    n_items = sum(len(m["items"]) for m in course["modules"]) + sum(len(f["items"]) for f in course["finals"])
    print(f"{slug:14s} {len(course['modules']):2d} modules  {n_items:4d} items  {len(js)//1024:5d} KB")


def figs(slug, html):
    # <img data-fig="x"> -> <img src="content/<slug>/fig/x.svg">
    return re.sub(r'<img data-fig="([^"]+)"', lambda m: f'<img src="content/{slug}/fig/{m.group(1)}.svg"', html or "")


def mcq(id, n, q, ch, cor, sol, tag=""):
    return {"id": id, "n": n, "type": "mcq", "tag": tag, "q": q, "ch": ch, "cor": cor, "sol": sol}


# ---- EDCT / DE1: data/lessons.json + data/questions.json, figures in fig/ ----
def conv_json_pair(slug, code, title, ref, key):
    src = REV / slug
    L = json.loads((src / "data/lessons.json").read_text(encoding="utf8"))
    Q = json.loads((src / "data/questions.json").read_text(encoding="utf8"))
    tag = {"c": "concept", "p": "solve"}
    mods = []
    for k, t in Q["titles"].items():
        n = int(k)
        mods.append({"n": n, "title": t, "short": t, "ref": "", "goals": L.get("outline", {}).get(k, []),
                     "lesson": figs(slug, L.get(k, "")), "formulas": "",
                     "items": [mcq(x["id"], n, figs(slug, x["q"]), x["o"], x["k"], figs(slug, x["e"]), tag.get(x.get("t"), ""))
                               for x in Q["quizzes"][k]]})
    finals = [{"id": "ABC"[i], "items": [mcq(x["id"], x["m"], figs(slug, x["q"]), x["o"], x["k"], figs(slug, x["e"]), tag.get(x.get("t"), "")) for x in f]}
              for i, f in enumerate(Q["finals"])]
    if (src / "fig").exists():
        shutil.copytree(src / "fig", OUT / slug / "fig", dirs_exist_ok=True)
    write(slug, {"slug": slug, "code": code, "title": title, "ref": ref, "kind": "course", "sheet": figs(slug, L.get("sheet", "")),
                 "legacy": {"key": key, "fmt": "a"}, "modules": mods, "finals": finals})


# ---- AEM: data.json ----
def conv_aem():
    D = json.loads((REV / "aem/data.json").read_text(encoding="utf8"))
    mods = [{"n": m["m"], "title": m["title"], "short": m.get("short", m["title"]), "ref": "", "goals": m.get("goals", []),
             "lesson": m.get("lesson", ""), "formulas": "",
             "items": [mcq(q["key"], m["m"], q["q"], q["ch"], q["cor"], q["sol"]) for q in m["quiz"]]} for m in D["modules"]]
    finals = [{"id": f["set"], "items": [mcq(q["key"], q.get("mod", 0), q["q"], q["ch"], q["cor"], q["sol"]) for q in f["items"]]} for f in D["finals"]]
    write("aem", {"slug": "aem", "code": "ECEN 203", "title": "Advanced Engineering Mathematics for ECE", "ref": "", "kind": "course",
                  "sheet": "", "legacy": {"key": "aem-ecen30024-progress-v1", "fmt": "pick"}, "modules": mods, "finals": finals})


# ---- Comm 1 / Comm 2: inline DATA {modules, finals[{id, items}]} ----
def conv_comm(slug, code, title, key):
    D = grab_inline(REV / slug / "index.html")
    tag = {"c": "concept", "n": "solve", "p": "solve"}
    mods = [{"n": m["m"], "title": m["title"], "short": m.get("short", m["title"]), "ref": "", "goals": m.get("goals", []),
             "lesson": m.get("lesson", ""), "formulas": m.get("formulas", ""),
             "items": [mcq(q["key"], m["m"], q["q"], q["ch"], q["cor"], q["sol"], tag.get(q.get("kind"), "")) for q in m["quiz"]]}
            for m in D["modules"]]
    finals = [{"id": f["id"].upper(), "items": [mcq(q["key"], q.get("m", 0), q["q"], q["ch"], q["cor"], q["sol"], tag.get(q.get("kind"), "")) for q in f["items"]]}
              for f in D["finals"]]
    write(slug, {"slug": slug, "code": code, "title": title, "ref": "", "kind": "course", "sheet": "",
                 "legacy": {"key": key, "fmt": "mark"}, "modules": mods, "finals": finals})


# ---- Elec 2: inline JSON {modules[n, guide, formulas[[name, tex]]], finals[[...]]} ----
def conv_elec2():
    D = grab_inline(REV / "elec2/index.html")
    def ftab(rows):
        if not rows:
            return ""
        return '<div class="fgrid">' + "".join(f'<div class="fi"><div class="fn">{n}</div><div class="eq">\\[{t}\\]</div></div>' for n, t in rows) + "</div>"
    mods = [{"n": m["n"], "title": m["title"], "short": m.get("short", m["title"]), "ref": m.get("ref", ""), "goals": m.get("goals", []),
             "lesson": m.get("guide", ""), "formulas": ftab(m.get("formulas")),
             "items": [mcq(q["key"], m["n"], q["q"], q["ch"], q["cor"], q["sol"]) for q in m["quiz"]]} for m in D["modules"]]
    finals = [{"id": "ABC"[i], "items": [mcq(q["key"], q.get("m", 0), q["q"], q["ch"], q["cor"], q["sol"]) for q in f]} for i, f in enumerate(D["finals"])]
    sheet = "".join(f'<h3>{m["n"]}. {m["title"]}</h3>{m["formulas"]}' for m in mods if m["formulas"])
    write("elec2", {"slug": "elec2", "code": "ECEN 204", "title": "Electronics 2: Electronic Circuit Analysis and Design", "ref": "Boylestad & Nashelsky",
                    "kind": "course", "sheet": sheet, "legacy": {"key": "ecen204-progress-v1", "fmt": "mark"}, "modules": mods, "finals": finals})


# ---- MATH / GEAS crash drills: days with groups W, TA, TB, M, I, P ----
GROUP = {"W": "warm-up", "TA": "try-it", "TB": "try-it", "M": "MCQ drill", "I": "identification", "P": "problem"}
def conv_drill(slug, title, subject, key):
    D = grab_inline(REV / slug / "index.html")
    mods = []
    for d in D:
        items = []
        for g, lst in d["groups"].items():
            for q in lst:
                kind = q.get("kind", "mcq")
                it = {"id": q["key"], "n": d["d"], "type": "mcq" if (kind == "mcq" and "ch" in q) else ("id" if kind == "id" else "ps"),
                      "tag": GROUP.get(g, g), "q": q["q"], "sol": q.get("sol", "")}
                if "ch" in q:
                    it.update(ch=q["ch"], cor=q["cor"])
                if q.get("a"):
                    it["a"] = q["a"]
                if q.get("fig"):
                    it.update(fig=q["fig"], figw=q.get("figw"))
                items.append(it)
        mods.append({"n": d["d"], "title": d["title"], "short": d.get("short", ""), "ref": "", "goals": d.get("goals", []),
                     "lesson": d.get("lessonA", "") + d.get("lessonB", ""), "formulas": d.get("formulas", "") if isinstance(d.get("formulas"), str) else "",
                     "items": items})
    write(slug, {"slug": slug, "code": subject + " drill", "title": title, "ref": "", "kind": "drill", "subject": subject, "sheet": "",
                 "legacy": {"key": key, "fmt": "mark"}, "modules": mods, "finals": []})


if __name__ == "__main__":
    conv_json_pair("edct", "ECEN 201", "Electronics 1: Electronic Devices and Circuits Theory", "Boylestad & Nashelsky; PUP course module", "edct-v1")
    conv_json_pair("de1", "ECEN 205", "Digital Electronics 1: Logic Circuits and Switching Theory", "Floyd; Mano & Ciletti", "de1-v1")
    conv_aem()
    conv_comm("comm1", "ECEN 202", "Communications 1: Principles of Communication Systems", "comm1-tracker-v1")
    conv_comm("comm2", "ECEN 206", "Communications 2: Modulation & Coding Techniques", "comm2-tracker-v1")
    conv_elec2()
    conv_drill("math-11-days", "MATH in 11 Days", "MATH", "math7-progress-v1")
    conv_drill("geas-10-days", "GEAS in 10 Days", "GEAS", "geas7-progress-v1")
