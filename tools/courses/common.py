"""Shared helpers for course builders (tools/courses/<course>.py -> content/<slug>/course.js).

Computational items are generated from templates: the answer is computed in code, distractors come
from the usual student mistakes, and choices are shuffled with a fixed seed so builds are repeatable.
"""
import json, math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PREFIX = [(1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "\\mu "), (1e-9, "n"), (1e-12, "p")]


def sig(x, n=4):
    """Round to n significant figures, as a clean string."""
    if x == 0:
        return "0"
    d = n - int(math.floor(math.log10(abs(x)))) - 1
    v = round(x, d)
    s = f"{v:.{max(d, 0)}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s


def eng(x, unit, n=4):
    """Engineering notation with an SI prefix, as inline LaTeX: \\(4.7\\,\\mathrm{k\\Omega}\\)."""
    if x == 0:
        return f"\\(0\\,\\mathrm{{{unit}}}\\)"
    for f, p in PREFIX:
        if abs(x) >= f * 0.9999:
            return f"\\({sig(x / f, n)}\\,\\mathrm{{{p}{unit}}}\\)"
    f, p = PREFIX[-1]
    return f"\\({sig(x / f, n)}\\,\\mathrm{{{p}{unit}}}\\)"


def num(x, n=4):
    return f"\\({sig(x, n)}\\)"


class Bank:
    """Collects items for one course. Use .add(...) for hand-written items, .mcq_num(...) for computed ones."""

    def __init__(self, slug, seed=1):
        self.slug = slug
        self.rng = random.Random(seed)
        self.ids = set()

    def _id(self, base):
        i = 1
        while f"{base}-{i:03d}" in self.ids:
            i += 1
        self.ids.add(f"{base}-{i:03d}")
        return f"{base}-{i:03d}"

    def _shuffle(self, ch, cor):
        order = list(range(len(ch)))
        self.rng.shuffle(order)
        return [ch[i] for i in order], order.index(cor)

    def add(self, base, n, q, ch, cor, sol, tag="concept", shuffle=True):
        """Hand-written MCQ. ch[cor] is the right answer."""
        assert len(set(ch)) == len(ch), f"duplicate choices in: {q[:60]}"
        if shuffle:
            ch, cor = self._shuffle(list(ch), cor)
        from soltidy import tidy                     # statement first, working equations on their own lines
        return {"id": self._id(base), "n": n, "type": "mcq", "tag": tag, "q": q, "ch": ch, "cor": cor, "sol": tidy(sol)}

    def mcq_num(self, base, n, q, right, wrong, unit, sol, tag="solve", digits=4):
        """Computed MCQ. right = value, wrong = list of distractor values (mistake answers).
        Values are formatted with eng(); collisions are replaced with scaled versions."""
        fmt = (lambda v: eng(v, unit, digits)) if unit is not None else (lambda v: num(v, digits))
        ch = [fmt(right)]
        for w in wrong:
            s = fmt(w)
            k = 0
            while s in ch and k < 6:
                w = w * (1.37 if k % 2 == 0 else 0.61); s = fmt(w); k += 1
            if s not in ch:
                ch.append(s)
        k = 0
        while len(ch) < 4:
            s = fmt(right * [1.5, 0.5, 2, 0.25, 3][k]); k += 1
            if s not in ch:
                ch.append(s)
        ch = ch[:4]
        return self.add(base, n, q, ch, 0, sol, tag)


def write_course(course):
    d = ROOT / "content" / course["slug"]
    d.mkdir(parents=True, exist_ok=True)
    js = f'(window.CONTENT = window.CONTENT || {{}})["{course["slug"]}"] = ' + json.dumps(course, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (d / "course.js").write_text(js, encoding="utf8")
    n = sum(len(m["items"]) for m in course["modules"]) + sum(len(f["items"]) for f in course["finals"])
    print(f"{course['slug']}: {len(course['modules'])} modules, {n} items, {len(js)//1024} KB")


def box(kind, title, body):
    """Lesson callout. kind: tip | trap | example | formula."""
    return f'<div class="box box-{kind}"><div class="box-title">{title}</div><div class="box-body">{body}</div></div>'


def fgrid(rows):
    """Formula grid: rows = [(name, latex), ...]. A value that starts with "T:" is a fact in words, shown as text."""
    f = lambda a, b: (f'<div class="fi"><div class="fn"><b>{a}</b></div><div class="eq" style="margin-bottom:8px">{b[2:].strip()}</div></div>' if b.startswith("T:")
                      else f'<div class="fi"><div class="fn">{a}</div><div class="eq">\\[{b}\\]</div></div>')
    return '<div class="fgrid">' + "".join(f(a, b) for a, b in rows) + "</div>"


def pol(z, unit="", n=4):
    """Phasor in polar form as inline LaTeX: \\(5\\angle 36.87^\\circ\\,\\mathrm{V}\\)."""
    import cmath
    r, th = abs(z), math.degrees(cmath.phase(z))
    if abs(th) < 5e-4: th = 0.0
    u = f"\\,\\mathrm{{{unit}}}" if unit else ""
    return f"\\({sig(r, n)}\\angle {sig(th, n)}^\\circ{u}\\)"


def rect(z, unit="", n=4):
    """Complex number in rectangular form: \\((3+j4)\\,\\Omega\\)."""
    a, b = z.real, z.imag
    u = f"\\,\\mathrm{{{unit}}}" if unit else ""
    if abs(b) < 1e-9 * max(1, abs(a)): return f"\\({sig(a, n)}{u}\\)"
    if abs(a) < 1e-9 * max(1, abs(b)): return f"\\({'-' if b < 0 else ''}j{sig(abs(b), n)}{u}\\)"
    sgn = "-" if b < 0 else "+"
    return f"\\(({sig(a, n)}{sgn}j{sig(abs(b), n)}){u}\\)"


def _mcq_fmt(self, base, n, q, right, wrong, fmt, sol, tag="solve"):
    """Computed MCQ with a custom formatter (e.g. pol/rect). Duplicate strings are dropped and refilled."""
    ch = [fmt(right)]
    for w in wrong:
        s = fmt(w)
        if s not in ch: ch.append(s)
    k = 0
    for f in [1.5, 0.5, 2, 0.75, 3, 1.25]:
        if len(ch) >= 4: break
        s = fmt(right * f)
        if s not in ch: ch.append(s)
    return self.add(base, n, q, ch[:4], 0, sol, tag)


Bank.mcq_fmt = _mcq_fmt


# ───────── SymPy answers ─────────
def _same(a, b):
    """Numeric equality test for SymPy expressions (fast; replaces simplify)."""
    import sympy as sp, random
    try:
        d = sp.sympify(a) - sp.sympify(b)
        fs = sorted(d.free_symbols, key=str)
        if not fs:
            v = complex(sp.N(d)); return abs(v) < 1e-9
        rnd = random.Random(7)
        for _ in range(4):
            v = complex(sp.N(d.subs({s_: rnd.uniform(0.3, 1.7) for s_ in fs})))
            if abs(v) > 1e-7: return False
        return True
    except Exception:
        return str(a) == str(b)


def _mcq_sym(self, base, n, q, right, wrong, sol, tag="solve", wrap=None):
    """Symbolic MCQ: right/wrong are SymPy expressions. Choices equal to the answer (after simplify) are dropped.
    wrap(latex) can add text like '+C' or 'y='."""
    import sympy as sp
    right = sp.sympify(right)
    assert right.is_finite is not False and not right.has(sp.zoo, sp.nan, sp.oo, -sp.oo), "non-finite answer"
    w = wrap or (lambda s: s)
    fmt = lambda e: "\\(" + w(sp.latex(e)) + "\\)"
    ch, kept = [fmt(right)], [right]
    for e in wrong:
        s = fmt(e)
        if s in ch: continue
        if any(_same(e, k_) for k_ in kept): continue
        ch.append(s); kept.append(e)
        if len(ch) == 4: break
    k = 2
    while len(ch) < 4 and k < 40:
        e = right * k + (k - 1) if k % 2 == 0 else right - k; s = fmt(e)
        if s not in ch: ch.append(s)
        k += 1
    assert len(ch) == 4, "could not make 4 distinct choices"
    return self.add(base, n, q, ch, 0, sol, tag)


Bank.mcq_sym = _mcq_sym


def assemble(slug, code, title, ref, M, C, T, seed, prefix, n_concept=6, n_comp=14, fin_concept=2, fin_comp=8, blurb=None, unique=False, extra=None):
    """Standard course layout: per module quiz = n_concept + n_comp items; Finals A/B/C = per module fin_concept + fin_comp.
    T[n] = list of template functions rng -> tuple:
      ("num", q, right, wrong, unit, sol) | ("fmt", q, right, wrong, fmtfunc, sol) | ("sym", q, right, wrong, sol[, wrap]) | ("mcq", q, choices, sol)  (choices[0] right)
    unique=True: no question text repeats within one module quiz or one final set (new courses use it; older builds keep their items).
    """
    sets = {}
    import random
    bank = Bank(slug, seed=seed)
    modules, finals = [], {"A": [], "B": [], "C": []}
    for n in sorted(M):
        info, concepts, temps = M[n], C[n], T[n]
        assert len(concepts) >= n_concept + 3 * fin_concept, (slug, n, "concepts", len(concepts))
        assert len(temps) >= 4, (slug, n, "templates", len(temps))
        rng = random.Random(seed * 100 + n)
        cidx = list(range(len(concepts))); rng.shuffle(cidx)

        def comp(k, base):
            seen = sets.setdefault(base, set())
            for attempt in range(40 if unique else 8):
                try: out = temps[(k + attempt) % len(temps)](rng)
                except AssertionError: continue
                if unique and out[1] in seen and attempt < 39:
                    continue
                seen.add(out[1])
                try:
                    kind = out[0]
                    if kind == "num":
                        _, q, right, wrong, unit, sol = out; return bank.mcq_num(base, n, q, right, wrong, unit, sol)
                    if kind == "fmt":
                        _, q, right, wrong, f, sol = out; return bank.mcq_fmt(base, n, q, right, wrong, f, sol)
                    if kind == "sym":
                        wrap = out[5] if len(out) > 5 else None
                        return bank.mcq_sym(base, n, out[1], out[2], out[3], out[4], wrap=wrap)
                    if kind == "mcq":
                        return bank.add(base, n, out[1], out[2], 0, out[3], "solve")
                except AssertionError:
                    continue
            raise RuntimeError(f"{slug} M{n}: template kept failing")

        con = [bank.add(f"{prefix}-M{n}", n, concepts[i][0], concepts[i][1], 0, concepts[i][2]) for i in cidx[:n_concept]]
        cmp_ = [comp(k, f"{prefix}-M{n}") for k in range(n_comp)]
        items, ci = [], 0
        per = max(1, n_comp // n_concept)
        for k in range(n_concept):
            items += [con[k]] + cmp_[ci: ci + per]; ci += per
        items += cmp_[ci:]
        modules.append({"n": n, "title": info["title"], "short": info["short"], "ref": info.get("ref", ""), "goals": info["goals"],
                        "lesson": info["lesson"], "formulas": info["formulas"], "items": items})
        rest = cidx[n_concept:]
        for s, F in enumerate("ABC"):
            for i in rest[s * fin_concept:(s + 1) * fin_concept]:
                finals[F].append(bank.add(f"{prefix}-F{F}", n, concepts[i][0], concepts[i][1], 0, concepts[i][2]))
            for k in range(fin_comp + (extra or {}).get(n, 0)):
                finals[F].append(comp(k + 3 * s, f"{prefix}-F{F}"))
    sheet = "".join(f'<h3>M{m["n"]}. {m["title"]}</h3>{m["formulas"]}' for m in modules)
    course = {"slug": slug, "code": code, "title": title, "ref": ref, "kind": "course", "sheet": sheet, "modules": modules,
              "legacy": {"key": f"{slug}-tracker-v1", "fmt": "mark"}, "finals": [{"id": F, "items": finals[F]} for F in "ABC"]}
    if blurb: course["blurb"] = blurb
    write_course(course)
    return course


def add_figs(slug, M, T):
    """Draw this course's figures (tools/courses/figs.py) and wire them in:
    lesson figures go just before the first box of the module's lesson; problem figures go under the question text."""
    import functools
    import figs
    lesson, quest = figs.BUILD[slug]()
    tag = lambda name, w, cap=None: (f'<div class="fig"><img src="content/{slug}/fig/{name}.svg" alt="{name.replace("_", " ")}" style="max-width:{w}px">'
                                     + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")
    for n, items in lesson.items():
        block = "".join(tag(name, 520, cap) for name, cap in items)
        L = M[n]["lesson"]
        if "<!--FIGS-->" in L: M[n]["lesson"] = L.replace("<!--FIGS-->", block, 1); continue
        i = L.find('<div class="box')
        M[n]["lesson"] = L + block if i < 0 else L[:i] + block + L[i:]
    used = set()
    for n in T:
        for k, f in enumerate(T[n]):
            if f.__name__ in quest:
                name, w = quest[f.__name__]; used.add(f.__name__)
                def wrap(r, _f=f, _t=tag(name, w)):
                    t = _f(r); return (t[0], t[1] + _t) + tuple(t[2:])
                T[n][k] = functools.wraps(f)(wrap)
    for n in M: M[n]["lesson"] = M[n]["lesson"].replace("<!--FIGS-->", "")
    missing = set(quest) - used
    assert not missing, (slug, "figure templates not found", missing)
