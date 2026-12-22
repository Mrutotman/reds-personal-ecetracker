# Red's Personal ECE Tracker

A course-by-course, module-by-module progress tracker for **BS Electronics Engineering** students in the Philippines,
built around the **PRC Electronics Engineers Licensure Exam (ECELE)**. Every module is tagged to a line of the board's
Table of Specifications, so the app can tell you how ready you are for each board subject, not just each class.

No build step, no server, no account. Plain HTML + JS on GitHub Pages. Installable on your phone and usable offline.

## Features

- **Reviewers**: each course has its own reviewer (lessons, 20-item quizzes, 3 final sets, formula sheet, misses) that opens inside the site. Answers you give there feed the hub's scores, exams and misses.
- **Exams**: take finals in exam mode (timer, submit, per-module breakdown, review), or build your own exam from any courses and modules — set item count, time limit, pool (quizzes / finals), only new or missed items, shuffled order and choices.
- **Missed items**: every wrong answer in one place, retry until it clears.

- **First-run setup**: pick your school preset, year, term and target exam month.
- **Home**: board readiness per subject, pace to your exam, this semester's courses, modules due for review, gaps, and the whole curriculum.
- **Course pages**: status per module (4 levels, names are yours), 1–5 confidence, notes, last studied, review reminders (14 days after Reviewed, 30 after Mastered).
- **Quiz scores**: your quiz score shows next to each module, with a flag when your rating and your score disagree.
- **Board map**: all 4 subjects (Math 20%, GEAS 20%, Electronics 30%, EST 30%), every TOS line with its item count and the modules covering it.
- **Pass check**: 70% weighted average, no subject below 60% (RA 9292 Sec. 18).
- **Pace**: weeks left, readiness needed per week, your actual rate from daily history, plus "on track" or "behind" per subject.
- **Customizable**: serif (LaTeX-like) or sans lesson font, math size, page width, solutions open or closed, 7 themes plus auto, a full color editor (live preview, contrast warning, export and share themes), compact or comfy layout, font size, card, list or table curriculum views, home sections you can show, hide and reorder, and renameable status levels.
- **Sync (optional)**: a secret GitHub Gist in *your* account holds your progress, quiz and exam answers, and your theme. The token stays in your browser.

## Use it

1. Open the site (GitHub Pages link).
2. Answer the 4 setup questions.
3. Open a course and start marking modules.
4. On a phone, use your browser's menu → *Add to Home Screen* (or *Install app*).

Your progress lives in your browser. **Back it up**: go to Settings → Data → Export, or turn on Gist sync.

### Gist sync setup
1. GitHub → Settings → Developer settings → **Fine-grained tokens** → Generate.
2. Under permissions, set only **Gists: Read and write**.
3. Paste the token in Settings → Sync → Connect. Do the same on your other devices.

Sync pulls when you open the app and pushes a few seconds after a change. When both sides changed, the newer one wins and the older one is kept as `backup-*.json` in the gist.
Font size and density stay per device.

## Board basis

PRC Board of Electronics Engineering, *Enhanced Tables of Specifications*, Res. 2022-10:
<https://www.prc.gov.ph/sites/default/files/EE2022-10%20TOS.pdf>

| Subject | Weight | TOS courses |
|---|---|---|
| Mathematics | 20% | Diff Calc, Integral Calc, DE, AEM, EDA, plus the math parts of EM, SSP and FCS |
| GEAS | 20% | Chem, Physics 1–2, Eng Econ, Eng Mgmt, Technopreneurship, MatSci, Comp Prog, Env Sci, ECE Laws, CAD |
| Electronics Engineering | 30% | DC and AC circuits, EM, Elec 1–3, Logic Circuits, Micro, FCS |
| Electronic Systems & Technologies | 30% | SSP, Comm 1–4, Elec 3 |

**Readiness** = for each TOS line, the average status of every module that covers it (Learning ⅓, Reviewed ⅔, Mastered 1), times the line's item count. Lab courses don't count.

## Layout

```
index.html                 app shell (add a <script> per preset here)
manifest.webmanifest, sw.js  installable app + offline cache
assets/app.js              views, state, pace
assets/themes.js           theme presets + contrast check
assets/content.js          loads course content, imports old reviewer answers
assets/study.js            lessons, quizzes, finals, exam builder, misses
assets/sync.js             Gist sync
assets/validate.js         preset checker (app + CI)
data/tos.js                PRC TOS: subject → course → line [id, topic, items]
data/presets/*.js          school curricula
content/<slug>/course.js   course content (lessons, items, finals)
vendor/katex/              KaTeX (MIT) for offline math
tools/validate.js          `node tools/validate.js`
```

## Add your school

1. Copy `data/presets/pup-2022.js` to `data/presets/<school>-<year>.js`, change `id`, `name`, `school`, `terms`, and the courses.
   - Module = `[title, [TOS line ids], { gap: true }?]`. Every id must exist in `data/tos.js`.
   - `y` = year level, `s` = term (1, 2, 3 = summer). `kind`: `board`, `lab` or `milestone`.
2. Add `<script src="data/presets/<file>.js"></script>` to `index.html` and the file to `SHELL` in `sw.js`.
3. Run `node tools/validate.js`. It must print "All good."
4. Open a pull request. CI runs the same check.

To try a preset without a PR, use Settings → Data → **Export current preset**, edit the JSON, then **Import preset**.

## Build a new course reviewer

1. Write the content builder `tools/courses/<course>.py` (see `circuits1.py`): lessons, concept items, computed problems. Run it to make `content/<slug>/course.js`.
   Figures: add a `build_<slug>()` to `tools/courses/figs.py` (matplotlib or schemdraw → `content/<slug>/fig/*.svg`) and call `add_figs("<slug>", M, T)` before `assemble`. It returns lesson figures per module and problem figures per template name.
2. `cd tools && npm i` once, then `node tools/courses/make_reviewer.js <slug>` makes `reviewers/<slug>/index.html` from the Comm 2 reviewer template (math pre-rendered, figures inlined).
3. In the preset, add `content: "<slug>", reviewer: { path: "reviewers/<slug>/index.html", key: "<slug>-tracker-v1" }` to the course.

## Content format

Each course's study material is one file: `content/<slug>/course.js`, linked from a preset course with `content: "<slug>"`.

```js
(window.CONTENT = window.CONTENT || {})["<slug>"] = {
  slug, code, title, ref, kind: "course",          // or "drill" (board drills, + subject)
  sheet: "<html formula sheet>",
  modules: [{ n: 1, title, short, ref, goals: [], lesson: "<html>", formulas: "<html>", items: [Item] }],
  finals:  [{ id: "A", items: [Item] }, { id: "B", ... }, { id: "C", ... }]
};
// Item = { id, n (module), type: "mcq" | "id" | "ps", tag, q, ch: [], cor, a, sol, fig }
```

- Math: write LaTeX with `\\( … \\)` (inline) or `\\[ … \\]` (display). KaTeX renders it offline (`vendor/katex`).
- `mcq` = multiple choice (`ch`, `cor` = index of the right choice). `id` = type the answer, then self-check against `a`. `ps` = solve on paper, reveal, self-check.
- Course module N lines up with the preset's module N (gap modules last).
- `node tools/validate.js` checks every content file (unique ids, valid answers, modules exist).

## Course content

The material in `content/` is my personal study notes for my own courses, shared for my blockmates. They cite their
sources (Boylestad, Floyd, Hayt, the PUP course modules and others). Rights in those works stay with their owners.
If you own quoted content and want it removed, open an issue.

## License

- Code: [MIT](LICENSE)
- Presets and module mappings: [CC BY-NC-SA 4.0](LICENSE-DATA.md)
- PRC TOS: PRC's public document, cited only.

## Run locally

```
python3 -m http.server 8000     # then open http://localhost:8000
```
Opening `index.html` directly works too; offline install needs a server.
