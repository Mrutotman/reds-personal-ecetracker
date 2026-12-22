"""Write the full AEM lessons (aem_lessons.py) into reviewers/aem/data.json.
Quizzes, finals, goals and saved progress are untouched. Figures already in a lesson are kept and placed at the <!--FIGS--> slot.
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
    figs = "".join(re.findall(r"<figure[\s\S]*?</figure>|<div class=\"fig\">[\s\S]*?</div>\s*</div>|<img [^>]*>", old))
    m["lesson"] = new.replace("<!--FIGS-->", figs, 1)
path.write_text(json.dumps(d, ensure_ascii=False))
print("AEM lessons:", [len(re.sub(r"<[^>]+>", " ", L[k]).split()) for k in sorted(L)], "words")
