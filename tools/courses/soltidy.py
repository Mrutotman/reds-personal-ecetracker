r"""Lay out worked solutions the way the hand-made reviewers do: a plain statement first, then each working
equation on its own centred line, then any note.

    "\(I=V/R=220/560=\)<span class='ans'>\(392.9\,\mathrm{mA}\)</span>."
becomes
    "\[I = V/R = 220/560 = 392.9\,\mathrm{mA}\]"

Rules
- An inline equation that ends in "=" and is followed by the answer span is joined with the answer into one display line.
  A unit written just after the span (" m", " g/cm³") goes into the display line too.
- Any other inline math that is an equation (has =, ⇒, ≈ …) and is long enough to be "working" also becomes a display line.
- Back-to-back display lines (separated only by ; , "and") are stacked in one centred block.
- The text before a display block becomes its lead-in and ends with a colon; short math stays inline.
"""
import re

_TOK = re.compile(r"\\\((.*?)\\\)|<span class='ans'>(.*?)</span>", re.S)
_REL = re.compile(r"=|\\Rightarrow|\\approx|\\to\b|\\implies|\\Longrightarrow|\\iff|\\le\b|\\ge\b|\\lt\b|\\gt\b|[<>]")
_UNIT = re.compile(r"^\s*((?:[A-Za-zΩμ°%₱/³²·⁻¹\-]|\^\d){1,10})(?=$|[\s.,;)])")
_JOIN = re.compile(r"^\s*(?:[;,]|and|;\s*and|,\s*and)?\s*$", re.I)
_UNIT_WORDS = {"a", "an", "and", "the", "is", "in", "of", "or", "to", "at", "by", "it", "as", "on", "for", "so", "if", "be", "per", "not", "no", "with", "from"}


def _tx(t):
    """Text for \\text{}: escape TeX specials."""
    return "".join("\\" + c if c in "%#&$_" else c for c in t.replace("}", ""))


_SUP = {"²": "^2", "³": "^3", "⁻¹": "^{-1}", "⁻²": "^{-2}", "⁻³": "^{-3}"}


def _unit_tex(u):
    """Unit written after an answer → TeX: "%" → \\%, "g/cm³" → \\ \\mathrm{g/cm^3}, "mA" → \\ \\text{mA}."""
    if u == "%":
        return r"\%"
    if re.search(r"[²³⁻¹]", u):
        for k in sorted(_SUP, key=len, reverse=True):
            u = u.replace(k, _SUP[k])
        return r"\ \mathrm{" + u.replace("·", r"\cdot ").replace("Ω", r"\Omega ").replace("μ", r"\mu ").replace("°", r"^\circ ") + "}"
    return r"\ \text{" + _tx(u) + "}"


def _plain(tex):
    return re.sub(r"\\[a-zA-Z]+|[{}\\ ,;!]", "", tex)


def _is_work(tex, force=False):
    if not _REL.search(tex):
        return False
    return force or len(_plain(tex)) >= 14


def _ans_tex(inner):
    """Answer span content → TeX."""
    inner = inner.strip()
    m = re.fullmatch(r"\\\((.*)\\\)", inner, re.S)
    if m:
        return m.group(1)
    if "\\(" in inner or "<" in inner or re.search(r"[₱⁻¹²³]", inner):
        return None                                   # mixed markup or symbols KaTeX can't set: leave the sentence alone
    if re.fullmatch(r"[-−+]?\d[\d,]*(\.\d+)?(e[-+]?\d+)?", inner):
        return inner.replace("−", "-")
    return r"\text{" + _tx(inner) + "}"


def tidy(sol):
    if not sol or "\\(" not in sol or "\\[" in sol or "<div" in sol or "<ul" in sol or "<table" in sol:
        return sol
    parts, pos = [], 0                                     # ("t", text) / ("d", tex) / ("m", inline tex) / ("a", raw span)
    for m in _TOK.finditer(sol):
        if m.start() > pos:
            parts.append(["t", sol[pos:m.start()]])
        parts.append(["m", m.group(1)] if m.group(1) is not None else ["a", m.group(2)])
        pos = m.end()
    if pos < len(sol):
        parts.append(["t", sol[pos:]])

    for j in range(1, len(parts)):                         # "cost \(=…\)" → "\(\text{cost}=…\)"
        if parts[j][0] == "m" and parts[j][1].lstrip().startswith("=") and parts[j - 1][0] == "t":
            m = re.search(r"([A-Za-z][A-Za-z ()'\-]{0,30}?)\s*$", parts[j - 1][1])
            if m:
                parts[j - 1][1] = parts[j - 1][1][:m.start()]
                parts[j][1] = r"\text{" + _tx(m.group(1).strip()) + "} " + parts[j][1].lstrip()
    out = []
    i = 0
    while i < len(parts):
        k, v = parts[i]
        nxt = parts[i + 1] if i + 1 < len(parts) else None
        if k == "m" and v.rstrip().endswith(("=", r"\Rightarrow", r"\approx")) and nxt and nxt[0] == "a":
            a = _ans_tex(nxt[1])
            if a is not None:
                tex = v.rstrip() + " " + a
                i += 2
                if i < len(parts) and parts[i][0] == "t":            # unit written after the answer span
                    um = _UNIT.match(parts[i][1])
                    u = um.group(1) if um else ""
                    if um and u not in _UNIT_WORDS and not re.search(r"[₱]", u) and not (u.lower() in _UNIT_WORDS and u.islower()):
                        tex += _unit_tex(u)
                        parts[i][1] = parts[i][1][um.end():]
                out.append(["d", tex])
                continue
        if k == "m" and _is_work(v):
            out.append(["d", v]); i += 1; continue
        out.append([k, v]); i += 1

    if not any(k == "d" for k, _ in out):
        return sol
    changed = True
    while changed:                                         # an equation sitting next to a display line joins it
        changed = False
        for j, (k, v) in enumerate(out):
            if k != "m" or not _REL.search(v):
                continue
            for step in (-1, 1):
                q = j + step
                if 0 <= q < len(out) and out[q][0] == "t" and _JOIN.match(out[q][1]):
                    q += step
                if 0 <= q < len(out) and out[q][0] == "d":
                    out[j][0] = "d"; changed = True; break

    # stack consecutive display lines (only ; , "and" between them)
    merged = []
    for k, v in out:
        if k == "d" and merged:
            if merged[-1][0] == "D":
                merged[-1][1].append(v); continue
            if merged[-1][0] == "t" and _JOIN.match(merged[-1][1]) and len(merged) >= 2 and merged[-2][0] == "D":
                merged.pop(); merged[-1][1].append(v); continue
        merged.append(["D", [v]] if k == "d" else [k, v])

    html = []
    for idx, (k, v) in enumerate(merged):
        if k == "D":
            body = v[0] if len(v) == 1 else r"\begin{gathered}" + r"\\[3pt] ".join(v) + r"\end{gathered}"
            # lead-in text before the block ends with a colon
            if html:
                prev = html[-1].rstrip()
                if prev and not prev.endswith((":", ".", "?", "!", ">")):
                    html[-1] = re.sub(r"[\s;,]*$", "", html[-1]) + ":"
            html.append(r"\[" + body + r"\]")
        elif k == "t":
            t = v
            if idx > 0 and merged[idx - 1][0] == "D":
                t = re.sub(r"^\s*[.;,]\s*", "", t)               # punctuation that only closed the equation
                if t.strip():
                    t = " " + t.lstrip()
                    t = " " + t[1].upper() + t[2:] if t[1].islower() and not t[1:].startswith(("e.g", "i.e")) else t
                    t = t + t[1:] if t[0].islower() and not t.startswith(("e.g", "i.e")) else t
            html.append(t)
        elif k == "m":
            html.append(r"\(" + v + r"\)")
        else:
            html.append("<span class='ans'>" + v + "</span>")
    s = "".join(html)
    s = re.sub(r"(\\\])\s*(\S)", r"\1 \2", s)
    return s.strip()


if __name__ == "__main__":
    for t in [r"\(I=V/R=220/560=\)<span class='ans'>\(392.9\,\mathrm{mA}\)</span>.",
              r"\(R=V^2/P=12^2/1000=\)<span class='ans'>\(144\,\mathrm{m\Omega}\)</span>. (Current \(I=P/V=83.33\) A.)",
              r"\(W=2000\times5\times30/1000=300\,\mathrm{kWh}\); cost \(=300\times11.5=\)<span class='ans'>₱3450</span>.",
              r"\(A=\pi d^2/4=0.000002011\,\mathrm{m^2}\); \(R=\rho L/A=\)<span class='ans'>\(427.7\,\mathrm{m\Omega}\)</span>. Using \(d\) as the radius gives one fourth of this.",
              r"\(g(-2)=11\); \(f(11)=\)<span class='ans'>32</span>. (\(g(f(-2))=146\) is different.)",
              r"Swap: \(x=\dfrac{ay+b}{cy+d}\Rightarrow y(cx-a)=b-dx\Rightarrow f^{-1}(x)=\)<span class='ans'>\(\frac{4 x + 4}{x - 4}\)</span>.",
              r"Solve \(5 x - 2=4\): \(x=\)<span class='ans'>\(\frac{6}{5}\)</span>.",
              r"Period \(=2\pi/|b|=\)<span class='ans'>\(\pi\)</span>.",
              r"\(R=v_0^2\sin2\theta/g=\)<span class='ans'>55.17</span> m.",
              r"\(\rho=m/V=\)<span class='ans'>2.688</span> g/cm³.",
              r"Count the outermost-shell electrons: <span class='ans'>5</span>.",
              r"\(z_{11}=13\), \(z_{22}=18\), \(z_{12}=z_{21}=10\), \(\Delta_z=134\). <span class='ans'>\(13\,\Omega\)</span>",
              r"The shared shunt arm."]:
        print(tidy(t)); print()
