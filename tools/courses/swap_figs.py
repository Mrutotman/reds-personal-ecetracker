"""Rebuild chosen figures from figs.py and swap them into content/<slug> and the embedded copies in reviewers/<slug>.
Run: python3 tools/courses/swap_figs.py calc1:extrema,cycloid chem:galvanic ..."""
import base64, sys, tempfile
from pathlib import Path
import figs

ROOT = figs.ROOT
for arg in sys.argv[1:]:
    slug, names = arg.split(":"); keep = {p.stem: p.read_bytes() for p in (ROOT / "content" / slug / "fig").glob("*.svg")}
    figs.BUILD[slug](); page = ROOT / "reviewers" / slug / "index.html"; h = page.read_text(encoding="utf8")
    for n, old in keep.items():
        f = ROOT / "content" / slug / "fig" / f"{n}.svg"
        if n not in names.split(","): f.write_bytes(old); continue
        a, b = (base64.b64encode(x).decode() for x in (old, f.read_bytes())); c = h.count(a); h = h.replace(a, b); print(slug, n, "embedded copies:", c)
    page.write_text(h, encoding="utf8")
