# Course style guide

Every course reviewer in this tracker follows these rules. New courses must meet all of them before they ship;
`matsci.py` + `matsci_lessons.py` (Materials Science) is the reference implementation.

## 1. Lessons (`tools/courses/<slug>_lessons.py`, built with `lessonkit.py`)

- **Enough information to study from without the textbook.** Cover every topic of the module's syllabus line
  in the preset, with the theory behind each formula — not just the formula. A module lesson is typically
  15–30 KB of HTML. Thin lessons (a few paragraphs) are not acceptable.
- **Statement → equation → "where".** Every formula is introduced by a sentence that says what it means,
  then shown on its own line with `eq(...)`, then its symbols are listed with `where(...)` when they are not obvious.
  Never bury a working formula inside a sentence, and never stack several unrelated formulas in one `eq` block.
- **Sections** (`sec("1. …", …)`) in teaching order; tables (`tbl`) for comparisons and data; figures (`F(name, caption)`)
  placed in the section they illustrate.
- **Worked examples** (`ex(title, problem, steps, answer)`) after the idea they use — at least one per major
  formula group, with real values and every step shown. Compute every number in code before writing it.
- Each lesson ends with **Key ideas** (`tip`) and **Common mistakes** (`trap`).
- **Goals** (module `goals=[…]`) say what the student must be able to do; they appear as the study-guide box.
- Note textbook or module typos in a "Heads-up" box instead of copying them.

## 2. Formula sheet (`S` dict in the builder → module `formulas` and the course's Formula sheet page)

- Every formula the lesson teaches is on the sheet, one card per idea, in the **same notation** as the lesson.
- Every sheet formula is explained in the lesson. Check with the coverage audit (`texcov.js`): 0 weak entries.

## 3. Questions (`C` concept items, `T` computed templates, built by `common.assemble`)

- Per module quiz: 6 concept + 14 computed = 20 items. Finals A/B/C: 100 items each, using concept items not in
  the quiz and fresh computed values (`fin_concept`, `fin_comp` sized so a final is 100 items).
- At least 20 concept items and about 10–15 computed templates per module, so sets do not repeat.
  Pass `unique=True` to `assemble` so no question text repeats inside a quiz or a final.
- Computed answers are **calculated in code**; distractors are the real mistakes (wrong formula, unit slip,
  forgotten factor, °C instead of K, θ instead of 2θ …) — never random numbers.
- Solutions: a short statement, then the working equations (the formatter `soltidy.py` puts each on its own line),
  then the answer with its unit. Keep units inside math (`\ \mathrm{nm}`) when they sit between equations.
- Figures a problem needs go under the question text (`quest` map in `figs.py`).
- Math must render: run the KaTeX check on lessons, sheet and all items (0 errors). Avoid `₱` and bare `%`
  inside `\text{}`; write `<`/`>` in math as `\lt`/`\gt` (lessonkit does it for lessons).

## 4. Finals

- No Start or Submit gate. Each item shows its answer when picked (answer only, no worked solution), with Try again and a link to its module.
- The shared bar `assets/final-bar.js` adds the timer (starts on the first answer), answered and right counts. Every reviewer includes it.
- The score box sits at the end of the set: per-module counts, Retry my misses, Clear this set.

## 5. Ship checklist

1. `python3 tools/courses/<slug>.py` → `content/<slug>/course.js`
2. Coverage audit 0 weak; KaTeX 0 errors; no repeated questions; spot-check a sample of items and solutions.
3. `node tools/courses/make_reviewer.js <slug>` → `reviewers/<slug>/index.html`
4. Add `content` and `reviewer` to the course in the preset; open every module in a browser (no errors, figures load).
5. Bump the version (`sw.js` VERSION and every `?v=`), `node tools/validate.js` → "All good.", commit, push.

## 6. Figures

- New diagrams use `tools/courses/ckt.py` (circuits, blocks, small plots): Inter labels, blue/red/orange accents, no text on wires, nothing cut off. No handwriting or typewriter lettering, and no caption squeezed inside the drawing.
- Every figure sits in `<div class="fig">`; `assets/alive.css` draws the frame. Don't add a border in the drawing itself.
- A wire that feeds several parts gets a dot at each joint. Lines never run through a gate or a box.
- After editing: edct_figs.py, comm1_figs.py, comm2_figs.py, tidy_svg.py then de1_gates.py; swap_figs.py for the figs.py courses. Look at a contact sheet before shipping.

## 7. Phones and tablets

- `assets/mobile.js` + `assets/mobile.css` handle small screens for the hub and every reviewer (make_reviewer.js copies the tags with the template). Don't add per-course mobile rules.
- Keep `<nav id="nav">` with `a.on` on the current page and `#view` as the content box: the top bar, menu and tabs read them.
- Tap targets at least 42px, form fields 16px, no page wider than the screen. Check at 320, 390, 820 and 844x390 before shipping.

## Starting a new course
Use `authoring.py` (examples: `em_*.py`, `sssp_*.py`, `fcs_*.py`): write the sheet, lesson and concepts as plain text and the computed questions as `@c.t(n)` templates. It stops the build if a sheet formula is not used in the lesson.
Problem diagrams: `<slug>_draw.py` with `qfig.py`. One small inline SVG per question, drawn from that question's own numbers (`v.a`, `v.K` …), never showing the answer. Aim for a diagram in every template where a sketch helps. Look at a gallery of every template before shipping.
