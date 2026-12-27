r"""Compact authoring kit for new courses (em.py, sssp.py, fcs.py).

A course file calls  c = Course(slug, ...)  then, per module,
  c.module(n, title, short, ref, goals, sheet, lesson, concepts)   and   @c.t(n)  templates.

sheet:    "Name :: latex" lines. The lesson places a formula with "@Name", so the lesson and the sheet always match;
          the build stops if a sheet formula is never used in the lesson.
lesson:   light markup → the same HTML as lessonkit:
            # Section title          @Formula name          $ display latex (consecutive $ lines are aligned with &)
            where: sym = text ; sym = text               - bullet    1. numbered    | table | row | (first row = head)
            !figure | caption | width                     **bold**
            ex: title / text / $ steps / ans: text        tip: title + "- " items       trap: + "- " items
concepts: "question :: right :: wrong :: wrong :: wrong :: explanation" lines.
Anywhere: ‹python expression› is evaluated and written with 4 significant figures, so no number is typed by hand.
"""
import math, re, sys
from common import assemble, box, fgrid, sig
from lessonkit import eq, where, ul, ol, tbl, _MATH, _safe


def sci(x, n=4):
    """Number for use inside math: 0.0123, 45.6 or 3.25\\times10^{-9}."""
    if isinstance(x, str): return x
    if isinstance(x, complex):
        a, b = x.real, x.imag
        if abs(b) < 1e-9 * max(1, abs(a)): return sci(a, n)
        im = ("" if abs(abs(b) - 1) < 1e-9 else sci(abs(b), n))
        if abs(a) < 1e-9 * max(1, abs(b)): return ("-" if b < 0 else "") + "j" + im
        return f"{sci(a, n)}{'-' if b < 0 else '+'}j{im}"
    if x == 0 or abs(x) < 1e-15 and abs(x) < 1e-40: return "0"
    k = int(math.floor(math.log10(abs(x)) + 1e-12))
    if -3 <= k <= 5: return sig(x, n)
    return f"{sig(x / 10 ** k, n)}\\times10^{{{k}}}"


ENV = {k: getattr(math, k) for k in ("pi", "sin", "cos", "tan", "atan", "atan2", "acos", "asin", "sqrt", "exp", "log", "log10", "degrees", "radians", "hypot", "cosh", "acosh")}
ENV.update(e0=8.854e-12, mu0=4e-7 * math.pi, kc=1 / (4 * math.pi * 8.854e-12), c0=3e8, eta0=120 * math.pi, abs=abs, sum=sum, range=range, round=round, max=max, min=min, sci=sci)


_VAR = re.compile(r"[a-zA-Z](?![a-zA-Z])|\\(?:rho|lvert|mathbf|cos|sin|omega|delta|pi)\b")


def fill(s, g=None, l=None):
    g = {**ENV, **(g or {})}
    def f(m):
        v = eval(m[1], g, l or {}); v = v if isinstance(v, str) else str(v) if type(v) is int and abs(v) < 10**6 else sci(v)     # whole numbers stay exact
        if v in ("1", "-1") and _VAR.match(m.string, m.end()) and not re.search(r"[\d.}^_]$", m.string[:m.start()]): v = v[:-1]   # 1xy → xy
        if v == "1" and m.string[m.end():m.end() + 1] == "(" and m.string[:m.start()][-1:] in ("=", "+", "-", "{"): v = ""
        return v
    s = re.sub(r"‹(.+?)›", f, s)
    s = re.sub(r"(?<=\{)(-?)1(?=[a-z](?![a-z]))", r"\1", s)                                                                       # e^{-1t} → e^{-t}
    s = re.sub(r"(?<=\d)(?:[a-z]|\\rho|\\omega)\^\{0\}", "", s)                                                            # 27r^{0} → 27
    return re.sub(r"([a-z]|\\rho)\^\{1\}(?![\d.}])", r"\1", s)


_U = re.compile(r"\\\)\s+((?:[kmMnpGT]|\\mu )?(?:m|V|A|N|F|H|C|W|J|T|S|s|Hz|Wb|rad|dB|Np|kg)(?:/(?:m|s|km|m²|m³|A|rad|Wb))?|rad/sample|dB[mWK]|dBHz|A/W|bits?|turns|k?Pa|rpm|bar|m³/h)(?=[\s.,;)])")


def usol(s):
    """Fold a unit written after inline math into the math, so a display line keeps it: \\(E=5\\) V/m → \\(E=5\\ \\mathrm{V/m}\\)."""
    return _U.sub(lambda m: r"\ \mathrm{" + m[1].replace("²", "^2").replace("³", "^3") + r"}\)", s)


_big = lambda s: re.sub(r"\\frac(?![a-z])", lambda m: r"\dfrac", s)      # full-size fractions in questions and choices


LAST = {}                                                             # local variables of the last template that made an item (for its diagram)


def N(q, v, wrong, unit, sol, n=4):
    """Computed item. unit is LaTeX text for \\mathrm ('' for a pure number). ‹…› in q and sol sees the caller's variables."""
    fr = sys._getframe(1); LAST["v"] = dict(fr.f_locals); u = unit if unit in (r"^\circ", r"\%") else f"\\ \\mathrm{{{unit}}}" if unit else ""; fmt = lambda x: f"\\({sci(x, n)}{u}\\)"
    ok = []                                                           # a choice within 3% of another would only test rounding
    for w in wrong:
        if all(abs(w - x) > .03 * max(abs(w), abs(x)) for x in [v, *ok]): ok.append(w)
    for m in (.5, 2, 1.5, .25, 3):
        if len(ok) >= 3: break
        if v and all(abs(v * m - x) > .03 * max(abs(v * m), abs(x)) for x in ok): ok.append(v * m)
    wrong = ok
    loc = {**fr.f_locals, "ANS": f"<span class='ans'>{fmt(v)}</span>"}
    return ("fmt", _big(fill(q, fr.f_globals, loc)), v, wrong, fmt, usol(fill(sol, fr.f_globals, loc)))


def Mc(q, ch, sol):
    """Computed item whose choices are written out (vectors, polynomials, words). ch[0] is right; repeats are dropped."""
    fr = sys._getframe(1); LAST["v"] = dict(fr.f_locals); f = lambda s: fill(s, fr.f_globals, fr.f_locals); out = []
    for x in map(f, ch):
        if x not in out: out.append(x)
    assert len(out) >= 4, "needs 4 distinct choices"
    return ("mcq", _big(f(q)), [_big(x) for x in out[:4]], usol(f(sol)))


def vec(*c, u=("x", "y", "z"), n=4):
    """Vector in unit-vector form, inside math: 3a_x - 2a_z."""
    s = ""
    for v, a in zip(c, u):
        if abs(v) < 1e-9 * max(abs(w) for w in c) or v == 0: continue
        t = sci(abs(v), n); t = "" if t == "1" else t
        s += ("-" if v < 0 else "+" if s else "") + t + f"\\mathbf a_{{{a}}}"
    return s or "0"


def poly(c, x="s"):
    """Polynomial from coefficients, highest power first."""
    s, d = "", len(c) - 1
    for i, v in enumerate(c):
        if abs(v) < 1e-12: continue
        p = d - i; t = sci(abs(v)); t = "" if t == "1" and p else t
        s += ("-" if v < 0 else "+" if s else "") + t + ("" if p == 0 else x if p == 1 else f"{x}^{{{p}}}")
    return s or "0"


ENV.update(vec=vec, poly=poly)


def _subs(s):
    """Plain-text subscripts outside math: V_AB → V<sub>AB</sub>, a_x → a<sub>x</sub>."""
    return "".join(x if x.startswith("\\(") else re.sub(r"(?<![A-Za-z])([A-Za-zα-ωΓΩΦΨ])_\{?([A-Za-z0-9]+)\}?", r"\1<sub>\2</sub>", x) for x in re.split(r"(\\\(.*?\\\))", s))


def _split(t):
    """A long sheet entry that holds two formulas (joined by ,\\qquad) is stacked in the lesson, so it fits a phone."""
    n = len(re.sub(r"\\[a-zA-Z]+|[{}\\ ,;!^_]", "", t)); q = [x for x in re.split(r",?\\q?quad\s*(?!\\text)", t) if x.strip()]
    if n < 21 or len(q) < 2 or t.count("{") - t.count("}") or any(x.count("{") != x.count("}") or x.lstrip().startswith((r"\text", "(")) for x in q): return eq(t)
    return r"\[\begin{gathered}" + r"\\[6pt] ".join(q) + r"\end{gathered}\]"



def _rows(t):
    """A long working line that holds two results (A=…,\\qquad B=…) becomes two aligned rows."""
    n = len(re.sub(r"\\[a-zA-Z]+|[{}\\ ,;!^_&]", "", t)); q = [x.strip() for x in re.split(r",\\qquad\s*", t)]
    if n < 24 or len(q) < 2 or any("=" not in x or x.count("{") != x.count("}") or r"\text" in x for x in q): return [t]
    return [x if "&" in x else x.replace("=", "&=", 1) for x in q] if "&" in t else q


_E = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def cb(t): return f'<pre class="lb-pre">{_E(t.strip(chr(10)))}</pre>'            # code block in a question
def ic(s): return re.sub(r"`([^`]+)`", lambda m: "<code>" + _E(m[1]).replace("_", "&#95;") + "</code>", s)     # inline `code`; _ is protected from _subs
ENV.update(cb=cb)


class Course:
    def __init__(self, slug, code, title, ref, blurb, seed, prefix, env=None):
        self.a = dict(slug=slug, code=code, title=title, ref=ref, seed=seed, prefix=prefix, blurb=blurb); self.M, self.C, self.T, self.env = {}, {}, {}, env or {}

    def fig(self, name, w=520, cap=""):
        s = self.a["slug"]; self.figs = getattr(self, "figs", set()) | {name}
        return (f'<div class="fig"><img src="content/{s}/fig/{name}.svg" alt="{name.replace("_", " ")}" style="max-width:{w}px">' + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")

    def t(self, n):
        def d(f): self.T.setdefault(n, []).append(f); return f
        return d

    def module(self, n, title, short, ref, goals, sheet, lesson, concepts):
        S = [tuple(x.strip() for x in l.split("::", 1)) for l in sheet.strip().split("\n") if l.strip()]
        html = self.render(n, fill(lesson, self.env), dict(S))
        self.M[n] = dict(title=title, short=short, ref=ref, goals=[g.strip() for g in goals.strip().split("\n")], lesson=html,
                         formulas=fgrid([(k, "T:" + _subs(v[2:]) if v.startswith("T:") else v.replace("<", r"\lt ").replace(">", r"\gt ")) for k, v in S]))
        self.C[n] = []
        for l in fill(concepts, self.env).strip().split("\n"):
            if not l.strip(): continue
            p = [ic(x.strip()) for x in re.split(r"\s::\s", l)]; assert len(p) == 6, (n, len(p), l[:80]); self.C[n].append((p[0], p[1:5], p[5]))
        assert len(self.C[n]) >= 12, (n, "concepts", len(self.C[n]))

    def render(self, n, text, S):
        used, out, L, i = set(), [], text.strip().split("\n"), 0
        b = lambda s: _subs(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", ic(s)))
        def eqs(j):
            r = []
            while j < len(L) and L[j].startswith("$ "): r += _rows(L[j][2:].strip()); j += 1
            return eq(*r), j
        def block(j, stop=()):
            """One element starting at line j → (html, next line)."""
            s = L[j].strip()
            if s.startswith("@"):
                k = s[1:].strip(); used.add(k); p = next((x.strip() for x in reversed(L[:j]) if x.strip()), "#")
                # a formula with no sentence just before it gets its own name as the statement
                if S[k].startswith("T:"): return f"<p><b>{b(k)}:</b> {b(S[k][2:].strip())}</p>", j + 1
                return (f"<p><b>{b(k)}</b></p>" if re.match(r"[@#!|]|where:|ans:|\$ ", p) else "") + _split(S[k]), j + 1
            if s.startswith("$ "): return eqs(j)
            if s.startswith("where:"): return where(*[(q[0].strip(), b(q[1].strip())) for q in (p.split(" = ", 1) for p in s[6:].split(" ; "))]), j + 1
            if s.startswith("- ") or re.match(r"\d+\. ", s):
                r, o = [], not s.startswith("- ")
                while j < len(L) and (L[j].startswith("- ") if not o else re.match(r"\d+\. ", L[j])): r.append(b(re.sub(r"^(- |\d+\. )", "", L[j]))); j += 1
                return (ol if o else ul)(*r), j
            if s.startswith("|"):
                r = []
                while j < len(L) and L[j].startswith("|"): r.append([b(x.strip()) for x in L[j].strip().strip("|").split(" | ")]); j += 1
                assert len({len(x) for x in r}) == 1, (n, "table", r[0]); return tbl(r[0], *r[1:]), j
            if s.startswith("!"):
                p = [x.strip() for x in s[1:].split("|")]; return self.fig(p[0], int(p[2]) if len(p) > 2 else 520, b(p[1]) if len(p) > 1 else ""), j + 1
            return f"<p>{b(s)}</p>", j + 1
        while i < len(L):
            s = L[i].strip()
            if not s: i += 1; continue
            if s == "```":
                j = i + 1
                while L[j].strip() != "```": j += 1
                out.append(cb("\n".join(L[i + 1:j]))); i = j + 1; continue
            if s.startswith("# "): out.append(f"<h3>{_subs(s[2:])}</h3>"); i += 1; continue
            m = re.match(r"(ex|tip|trap):\s*(.*)", s)
            if m:
                kind, title = m.groups(); i += 1; r = []
                while i < len(L) and L[i].strip():
                    if L[i].startswith("ans:"): r.append(f"<p><b>Answer:</b> {b(L[i][4:].strip())}</p>"); i += 1; break
                    h, i = block(i); r.append(h)
                out.append(box({"ex": "example"}.get(kind, kind), {"ex": "Worked example — " + title, "trap": "Common mistakes"}.get(kind, title or "Key ideas"), "".join(r))); continue
            h, i = block(i); out.append(h)
        miss = set(S) - used; assert not miss, (self.a["slug"], n, "on the sheet but not in the lesson", miss)
        return _MATH.sub(_safe, "\n".join(out))

    def draw(self, D):
        """Put a diagram under the question of every template named in D (see qfig.py). Numbers and answers do not change."""
        from qfig import ns
        used = set()
        for n in self.T:
            for i, f in enumerate(self.T[n]):
                k = f.__name__
                if k in D:
                    used.add(k)
                    def g(r, _f=f, _d=D[k]): t = _f(r); q = _d(ns(LAST["v"])); return (t[0], t[1] + q.svg(), *t[2:]) if q else t
                    g.__name__ = k; self.T[n][i] = g
        assert not set(D) - used, (self.a["slug"], "no template for", set(D) - used)

    def cases(self, n, stem, D, note="", extra=()):
        """A template that gives one case and asks for its kind. D = {kind: [cases]}; ‹stem› holds {} for the case; note may hold {k} for the kind."""
        D = {k: [ic(x.strip()) for x in v.split("|")] for k, v in D.items()}; b = lambda s: _subs(ic(s))
        def f(r):
            k = r.choice(list(D)); w = [x for x in [*D, *extra] if x != k]; r.shuffle(w)
            LAST["v"] = {}; return ("mcq", stem.format(r.choice(D[k])), [b(k), *map(b, w[:3])], b(note.format(k=f"<b>{k}</b>")) if note else f"This is {b(k[0].lower() + k[1:] if k[1:2].islower() else k)}.")
        f.__name__ = f"cases{n}_{len(self.T.get(n, []))}"; assert len(D) + len(extra) >= 4, (n, stem); self.T.setdefault(n, []).append(f); return f

    def build(self, fin_concept=2, fin_comp=8, extra=None, **kw):
        from pathlib import Path
        d = Path(__file__).resolve().parents[2] / "content" / self.a["slug"] / "fig"
        r = assemble(**{k: self.a[k] for k in ("slug", "code", "title", "ref", "seed", "prefix", "blurb")}, M=self.M, C=self.C, T=self.T, fin_concept=fin_concept, fin_comp=fin_comp, unique=True, extra=extra or {}, **kw)
        miss = [f for f in getattr(self, "figs", ()) if not (d / f"{f}.svg").exists()]; print("figures missing:", miss) if miss else None
        for n in self.M: print(n, "lesson KB", round(len(self.M[n]["lesson"]) / 1024, 1), "concepts", len(self.C[n]), "templates", len(self.T[n]))
        return r
