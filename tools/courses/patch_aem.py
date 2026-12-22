"""Write the AEM lessons (aem_lessons.py), graphs (aem_figs.py) and added questions (aem_questions.py) into
reviewers/aem/data.json and the hub copy content/aem/course.js. Safe to re-run. Original questions keep their ids,
so saved answers stay valid; drills replaced in a final set are kept as `retired` {id: right choice} so a set
that was already submitted keeps its score.
  python3 tools/courses/aem_figs.py && python3 tools/courses/patch_aem.py
"""
import json, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from aem_lessons import L
from aem_questions import QUIZ, FINAL

ROOT = Path(__file__).resolve().parents[2]
path = ROOT / "reviewers" / "aem" / "data.json"
d = json.loads(path.read_text(encoding="utf8"))
_M = re.compile(r"\\\((.*?)\\\)", re.S)
safe = lambda t: _M.sub(lambda m: m.group(0).replace("<", r"\lt ").replace(">", r"\gt "), t)


def item(key, q, **extra):
    text, right, wrong, sol = q
    ch = [right, *wrong]; order = list(range(4)); random.Random(key).shuffle(order)
    return {"key": key, "q": safe(text), "ch": [safe(ch[k]) for k in order], "cor": order.index(0), "sol": safe(sol), **extra}


TITLE = {1: "Complex Numbers, Complex Functions, Infinite Series &amp; Power Series", 5: "Difference Equations, the z-Transform and the Discrete-Time Fourier Transform"}
GOALS = {1: ["Decide whether an infinite series converges with the nth-term, integral, comparison, alternating, ratio and root tests.", "Build Taylor and Maclaurin series and find their radius and interval of convergence."],
         5: ["Solve linear difference equations by recursion, by the classical method and by the z-transform, with initial conditions."]}
for m in d["modules"]:
    n = m["m"]
    m["title"] = TITLE.get(n, m["title"])
    base = m.setdefault("orig_goals", m["goals"])
    m["goals"] = [g for g in base if not (n == 1 and g.startswith("Build and use Taylor"))] + GOALS.get(n, [])
    if n == 5: m["goals"] = m["goals"][-1:] + [g.replace("; solve difference equations", "") for g in m["goals"][:-1]]   # difference equations come first
    m.pop("orig_lesson", None)
    m["lesson"] = L[n].replace("{{FIG}}", "../../content/aem/fig/")
    m["quiz"] = m["quiz"][:20] + [item(f"m{n}q{21 + k}", q) for k, q in enumerate(QUIZ.get(n, []))]
for k, f in enumerate(d["finals"], 1):
    ret = f.setdefault("retired", {}); pos = {q["key"]: i for i, q in enumerate(f["items"])}
    for j, (old, mod, q) in enumerate(FINAL[f["set"]]):
        new = f"f{k}q{101 + j}"
        i = pos[old] if old in pos else pos[new]
        if old in pos: ret[old] = f["items"][i]["cor"]
        assert f["items"][i]["mod"] == mod, (old, mod, f["items"][i]["mod"])
        f["items"][i] = item(new, q, mod=mod)
    assert len(f["items"]) == 100
path.write_text(json.dumps(d, ensure_ascii=False), encoding="utf8")

# hub copy
cpath = ROOT / "content" / "aem" / "course.js"
head, body = cpath.read_text(encoding="utf8").split('"] = ', 1)
course = json.loads(body.rstrip().rstrip(";"))
hub = lambda q, n: {"id": q["key"], "n": n, "type": "mcq", "tag": "", "q": q["q"], "ch": q["ch"], "cor": q["cor"], "sol": q["sol"]}
for m, c in zip(d["modules"], course["modules"]):
    assert m["m"] == c["n"]
    c.update(title=m["title"], goals=m["goals"], lesson=L[c["n"]].replace("{{FIG}}", "content/aem/fig/"), items=[hub(q, c["n"]) for q in m["quiz"]])
for f, c in zip(d["finals"], course["finals"]):
    c.update(items=[hub(q, q["mod"]) for q in f["items"]], retired=f["retired"])
cpath.write_text(head + '"] = ' + json.dumps(course, ensure_ascii=False) + ";\n", encoding="utf8")
print("AEM quiz sizes", [len(m["quiz"]) for m in d["modules"]], "finals", [len(f["items"]) for f in d["finals"]])
