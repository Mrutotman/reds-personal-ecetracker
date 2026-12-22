"""Write the full AEM lessons (aem_lessons.py) into reviewers/aem/data.json, replacing the short originals
(kept in the file as orig_lesson). Quizzes, finals, goals and saved progress are untouched.
  python3 tools/courses/patch_aem.py
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from aem_lessons import L

path = Path(__file__).resolve().parents[2] / "reviewers" / "aem" / "data.json"
d = json.loads(path.read_text())
for m in d["modules"]:
    new = L[m["m"]]
    old = m.get("orig_lesson") or m["lesson"]
    m["orig_lesson"] = old                         # keep the hand-written original for reference
    figs = "".join(re.findall(r"<figure[\s\S]*?</figure>|<img [^>]*>", old))   # keep any figures from the original
    m["lesson"] = new.replace("<!--FIGS-->", figs, 1)
path.write_text(json.dumps(d, ensure_ascii=False))
print("AEM lessons:", [len(re.sub(r"<[^>]+>", " ", m["lesson"]).split()) for m in d["modules"]], "words (incl. math source)")

# hub copy (content/aem/course.js) gets the same lessons
cpath = Path(__file__).resolve().parents[2] / "content" / "aem" / "course.js"
src = cpath.read_text(encoding="utf8")
head, body = src.split('"] = ', 1)
course = json.loads(body.rstrip().rstrip(";"))
by_n = {m["m"]: m["lesson"] for m in d["modules"]}
for m in course["modules"]:
    if m["n"] in by_n:
        m["lesson"] = by_n[m["n"]]
cpath.write_text(head + '"] = ' + json.dumps(course, ensure_ascii=False) + ";\n", encoding="utf8")
print("hub copy updated:", len(course["modules"]), "modules")
