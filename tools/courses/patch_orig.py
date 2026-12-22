r"""Put the full rewritten lessons (tools/courses/<slug>_full.py, dict L) into one of the original reviewers.
  python3 tools/courses/patch_orig.py comm1
- comm1 / comm2 / elec2: self-contained pages; math is pre-rendered with KaTeX and figures embedded as data URIs.
- edct / de1: lessons live in reviewers/<slug>/data/lessons.json (KaTeX renders in the page; figures by data-fig name).
The hub copy (content/<slug>/course.js) gets the same lessons. Quizzes, finals and saved progress are untouched."""
import base64, importlib, json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))


def prerender(d):
    out = subprocess.run(["node", str(HERE / "prerender.js")], input=json.dumps(d), capture_output=True, text=True, check=True)
    if out.stderr.strip():
        print(out.stderr.strip()[:2000])
    return json.loads(out.stdout)


def embed(slug, html):
    def rep(m):
        f = next((p for p in (HERE / "origfig" / slug).glob(m.group(1) + ".*")), None)
        assert f, (slug, m.group(1))
        mime = {"png": "image/png", "jpeg": "image/jpeg", "jpg": "image/jpeg", "svg": "image/svg+xml"}[f.suffix[1:]]
        return f'src="data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}"'
    return re.sub(r'data-orig="([^"]+)"', rep, html)


def main(slug):
    L = importlib.import_module(f"{slug}_full").L
    # hub copy
    cpath = ROOT / "content" / slug / "course.js"
    src = cpath.read_text(encoding="utf8")
    head, body = src.split('"] = ', 1); head += '"]' 
    course = json.loads(body.rstrip().rstrip(";"))
    if slug in ("comm1", "comm2", "elec2"):
        html = prerender({str(n): embed(slug, h) for n, h in L.items()})
        page = ROOT / "reviewers" / slug / "index.html"
        s = page.read_text(encoding="utf8")
        i = s.index("const DATA = ") + len("const DATA = ")
        data, end = json.JSONDecoder().raw_decode(s[i:])
        for m in data["modules"]:
            if str(m["m"]) in html:
                m["lesson"] = html[str(m["m"])]
        js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        page.write_text(s[:i] + js + s[i + end:], encoding="utf8")
        for m in course["modules"]:
            if str(m["n"]) in html:
                m["lesson"] = html[str(m["n"])]
    else:
        lp = ROOT / "reviewers" / slug / "data" / "lessons.json"
        d = json.loads(lp.read_text(encoding="utf8"))
        for n, h in L.items():
            d[str(n)] = h
        lp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf8")
        for m in course["modules"]:
            if m["n"] in L:
                m["lesson"] = re.sub(r'<img data-fig="([^"]+)"', lambda k: f'<img src="content/{slug}/fig/{k.group(1)}.svg"', L[m["n"]])
    cpath.write_text(head + " = " + json.dumps(course, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf8")
    print(slug, "lessons written:", sorted(L))


if __name__ == "__main__":
    main(sys.argv[1])
