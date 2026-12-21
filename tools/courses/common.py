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
        return {"id": self._id(base), "n": n, "type": "mcq", "tag": tag, "q": q, "ch": ch, "cor": cor, "sol": sol}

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
    """Formula grid: rows = [(name, latex), ...]."""
    return '<div class="fgrid">' + "".join(f'<div class="fi"><div class="fn">{a}</div><div class="eq">\\[{b}\\]</div></div>' for a, b in rows) + "</div>"
