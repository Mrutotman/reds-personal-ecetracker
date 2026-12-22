r"""Building blocks for long-form lessons, styled like the hand-made reviewers.

Rules the lessons follow:
- Explain in full sentences first; equations come after the idea, never crammed into a sentence.
- Every key equation sits on its own line (display math), followed by a "where" list for its symbols.
- Multi-step work uses aligned display math, one step per line.
- Each module ends with key ideas, common mistakes and worked examples.
- <!--FIGS--> marks where common.add_figs() puts the module's lesson figures.
"""
from common import box

FIGS = "<!--FIGS-->"


def sec(title, *parts):
    return f"<h3>{title}</h3>\n" + "\n".join(parts)


def p(text):
    return f"<p>{text}</p>"


def eq(*lines, tag=None):
    """Display equation. Several lines → aligned (use & for alignment)."""
    if len(lines) == 1 and "&" not in lines[0].replace(r"\&", ""):
        body = lines[0]
    else:
        body = r"\begin{aligned}" + r"\\[4pt] ".join(lines) + r"\end{aligned}"
    if tag:
        body += r"\qquad\text{(" + tag + ")}"
    return r"\[" + body + r"\]"


def where(*pairs):
    """Symbol list under an equation: where(("v_0", "initial speed (m/s)"), ...)."""
    items = "".join(f"<li>\\({s}\\) — {d}</li>" for s, d in pairs)
    return f'<p class="mini" style="margin:2px 0 0">where</p><ul class="where">{items}</ul>'


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def tbl(head, *rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>"


def tip(title, *items):
    return box("tip", title, ul(*items))


def trap(*items):
    return box("trap", "Common mistakes", ul(*items))


def ex(title, problem, steps, answer):
    """Worked example: problem text, list of aligned LaTeX steps, answer text."""
    body = p(problem)
    if steps:
        body += eq(*steps)
    body += p("<b>Answer:</b> " + answer)
    return box("example", "Worked example — " + title, body)


import re as _re
_MATH = _re.compile(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", _re.S)


def _safe(m):
    t = m.group(0)
    open_, close = t[:2], t[-2:]
    body = t[2:-2].replace("<", r"\lt ").replace(">", r"\gt ")
    return open_ + body + close


def lesson(*parts):
    """Join parts; inside math, write < and > as \\lt / \\gt so a page that renders math at runtime
    never mistakes them for HTML tags."""
    return _MATH.sub(_safe, "\n".join(parts))
