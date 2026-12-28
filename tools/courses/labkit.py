"""Labs for the hands-on courses. lab(...) collects them, write(slug) makes content/<slug>/labs.json.
checks, one for each line:
  num :: question :: value :: tolerance in % :: unit :: why :: hint
  rng :: question :: low :: high :: unit :: why :: hint
  mc  :: question :: right :: wrong :: wrong :: wrong :: why"""
import json, random, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; LABS = []
def md(t):
    """Paragraphs, - lists, | tables, $ display lines, ``` blocks, **bold**, `code`."""
    K = []; hold = lambda h: (K.append(h), f"\x00{len(K) - 1}\x00")[1]; E = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"```\n(.*?)```", lambda m: "\n" + hold(f'<pre class="lb-pre">{E(m[1])}</pre>') + "\n", t, flags=re.S); t = re.sub(r"`([^`\n]+)`", lambda m: hold(f"<code>{E(m[1])}</code>"), t); out, L = [], [x.rstrip() for x in t.strip().split("\n")]; i = 0
    sub = lambda s: s if "\\(" in s else re.sub(r"(?<![\w\\])(Δ?[A-ZηθΔλφ])_([A-Za-z]{1,5}|\d)(?!\w)", r"\1<sub>\2</sub>", s)
    inl = lambda s: sub(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s))
    while i < len(L):
        s = L[i].strip()
        if not s: i += 1; continue
        if s.startswith("$ "):
            R = []
            while i < len(L) and L[i].strip().startswith("$ "): R.append(L[i].strip()[2:]); i += 1
            out += ["\\[\\begin{aligned}" + "\\\\[4pt] ".join(r if "&" in r else "&" + r for r in R) + "\\end{aligned}\\]"] if len(R) > 1 or "&" in R[0] else [f"\\[{R[0]}\\]"]; continue
        if s[0] == "|":
            R = []
            while i < len(L) and L[i].strip().startswith("|"): R.append([inl(x.strip()) for x in L[i].strip().strip("|").split("|")]); i += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{x}</th>" for x in R[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in R[1:]) + "</tbody></table>"); continue
        if s.startswith("- "):
            R = []
            while i < len(L) and L[i].strip().startswith("- "): R.append(f"<li>{inl(L[i].strip()[2:])}</li>"); i += 1
            out.append("<ul>" + "".join(R) + "</ul>"); continue
        out.append(s if re.fullmatch("\x00\\d+\x00", s) and "<pre" in K[int(s[1:-1])] else f"<p>{inl(s)}</p>"); i += 1
    return re.sub("\x00(\\d+)\x00", lambda m: K[int(m[1])], "".join(out))
def one(t): h = md(t); return h[3:-4] if h.startswith("<p>") and h.count("<p>") == 1 and h.endswith("</p>") else h
def fmt(v): return f"{v:.4g}"
def lab(n, title, m=None, tool="", time="45 min", tested="", goal="", hand="", files=None, links=(), steps="", checks="", fixes="", more="", sol="", code=None, project=False):
    C = []; r = random.Random(1000 + n)
    for s in checks.strip().split("\n"):
        if not s.strip(): continue
        p = [x.strip() for x in s.split("::")]; k = p[0]
        if k == "mc": ch = p[2:6]; assert len(p) == 7 and len(set(ch)) == 4, s; q = ch[:]; r.shuffle(q); C.append(dict(q=one(p[1]), ch=[one(x) for x in q], cor=q.index(ch[0]), why=one(p[6]), hint=""))
        else:
            assert k in ("num", "rng") and len(p) in (6, 7), s; a, b = float(p[2]), float(p[3])
            lo, hi = (a, b) if k == "rng" else sorted((a - abs(a) * b / 100, a + abs(a) * b / 100)); e = f"{fmt(a)} to {fmt(b)}" if k == "rng" else f"about {fmt(a)}"
            C.append(dict(q=one(p[1]), lo=lo - 1e-12, hi=hi + 1e-12, u=p[4], why=one(p[5]), hint=one(p[6]) if len(p) > 6 else "", exp=e + (f" {p[4]}" if p[4] else "")))
    st = [one(x) for x in re.split(r"\n(?=\d+\. )", steps.strip()) if x.strip()]; st = [re.sub(r"^\d+\. ", "", x) for x in st]
    st = [one(re.sub(r"^\d+\.\s+", "", x)) for x in re.split(r"\n(?=\d+\. )", steps.strip()) if x.strip()]
    LABS.append(dict(n=n, m=m or n, title=title, tool=tool, time=time, tested=tested, goal=md(goal), hand=md(hand) if hand else "", files=[dict(name=k, text=v.strip("\n") + "\n") for k, v in (files or {}).items()], links=[list(x) for x in links], steps=st, checks=C,
                     fixes=[[one(y) for y in x.split("::")] for x in fixes.strip().split("\n") if x.strip()], more=md(more) if more else "", sol=sol.strip("\n"), code=dict(intro=md(code["intro"]), start=code["start"].strip("\n") + "\n", test=code["test"].strip()) if code else None, project=project))
def write(slug, setup=""):
    d = ROOT / "content" / slug; d.mkdir(parents=True, exist_ok=True); F = json.loads((d / "labfigs.json").read_text()) if (d / "labfigs.json").exists() else {}; [l.update(figs=F.get(str(l["n"]), [])) for l in LABS]; (d / "labs.json").write_text(json.dumps(dict(labs=LABS, setup=md(setup)), ensure_ascii=False)); print(slug, len(LABS), "labs")
def pack(slug, name=None, skip=("solutions",), shared={}):
    """content/<slug>/<slug>_labs.zip with all files that students need, from tools/labs/<slug>. shared: {folder in the zip: folder in tools/labs}"""
    import zipfile
    src = ROOT / "tools" / "labs" / slug; out = ROOT / "content" / slug / (name or f"{slug}_labs.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            r = f.relative_to(src)
            if f.is_file() and not (set(r.parts) & {"__pycache__", *skip}) and not r.name.startswith("gen"): i = zipfile.ZipInfo(f"{slug}_labs/{r}", (2026, 12, 27, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, f.read_bytes())
        for d, k in shared.items():
            k, ok = k if isinstance(k, tuple) else (k, lambda r: True)
            for f in sorted((src.parent / k).rglob("*")):
                r = f.relative_to(src.parent / k)
                if f.is_file() and "__pycache__" not in r.parts and ok(str(r)): i = zipfile.ZipInfo(f"{slug}_labs/{d}/{r}", (2026, 12, 27, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, f.read_bytes())
def ziplink(slug): return ("Download all files (zip)", f"../../content/{slug}/{slug}_labs.zip")
