---
name: slide-generator
description: >
  Turn an existing topic's reference monograph (topics/<topic>/reference/main.tex,
  produced by the tutorial-generator skill) into a Beamer slide deck, styled with the
  matching "Theory & Intuition" beamer template. Writes the deck to
  topics/<topic>/slides/main.tex and compiles topics/<topic>/slides/main.pdf.
  Trigger on phrases like "make slides for X", "create a slide deck for X",
  "turn the X reference into slides", "generate slides on X", "slidify X", or any
  request to produce lecture slides from a topic that already has a reference paper.
---

# Slide Generator

Condense an existing reference monograph into a Beamer lecture deck. This skill does
**not** invent new content — every slide is a distillation of material that already
exists in `topics/<topic>/reference/main.tex`. If that file doesn't exist yet, stop and
tell the user to generate it first (e.g. via the `tutorial-generator` skill).

---

## Input

- **Topic**: a name, number, or fragment identifying a directory under `topics/`
  (e.g. "decision theory", "02", "game theory"). Resolve fuzzily — repo directory
  names may contain typos (e.g. `03-game-theory-mechanism-degisn`).

## Step 1 — Resolve the Topic Directory

1. List the subdirectories of `topics/`.
2. Match the user's input against directory names by substring / fuzzy match,
   ignoring the leading number prefix and hyphens.
3. If exactly one match: proceed.
4. If zero or multiple plausible matches: list the candidates and ask the user
   to disambiguate — do not guess.
5. Confirm `topics/<dir>/reference/main.tex` exists. If it is missing, stop and tell
   the user this topic has no reference yet; do not fabricate slide content from
   scratch under this skill.

## Step 2 — Load the Style

The Beamer style lives in a single reusable package at the project root:
`{project_root}/beamer-style.sty`

Do not copy a preamble into the new deck. Instead, load the style with
`\usepackage{...}`, using a relative path back to the project root (e.g.
`../../../beamer-style` for a file at `topics/<topic>/slides/main.tex`). Then set
`\title`, `\subtitle`, `\author`, `\institute`, `\date` as usual.

```latex
\documentclass[11pt,aspectratio=169]{beamer}
\usepackage{../../../beamer-style}

\title{...}
\subtitle{Lecture Slides}
\author{~}       % use a literal "~", not "{}" -- beamer mishandles a fully
\institute{~}     % empty \author/\institute and throws a cryptic error
\date{\today}

\begin{document}
...
```

Do not modify `beamer-style.sty` itself for a single deck — it is shared across
every topic.

The style already provides, ready to use:
- `block` / `exampleblock` / `alertblock` (navy / pine / wine) for everyday content.
- The six named boxes `defbox`, `thmbox`, `propbox`, `exbox`, `intbox`, `rembox`,
  color-matched to the monograph so ported content looks identical to its source.
- Automatic gold-sidebar section-divider slides on every `\section{}`.

## Step 3 — Read and Parse the Reference

Read the full `reference/main.tex`. For each `\section{...}` in the **main body**
(skip the appendix sections — see below), extract in order:
- The section title.
- The motivation prose that opens the section (before the first box).
- Each `tcolorbox` block in the section, with its type (`defbox`/`thmbox`/`propbox`/
  `exbox`/`intbox`/`rembox`), title, and content.
- Any proof text between a `thmbox`/`propbox` and the next box.

**Skip these sections entirely** — they are reference material, not lecture content:
Mathematical Prerequisites, Proofs of Main Theorems, Glossary (of Key Concepts),
Further Reading. If the deck should point students to these, a single closing
"Further Reading" slide with 3–5 top entries is enough (see Step 5).

## Step 4 — Condensation Rules

Slides are not paper paragraphs. Apply these rules converting extracted content into
frames:

**One idea per frame.** Never put more than one box on a frame unless both are very
short (e.g. a one-line defbox plus a one-line remark) and clearly belong together.

**Motivation becomes bullets, not prose.** Compress the section's opening paragraph(s)
into 2–4 short bullet points on the section's first content frame. Never paste full
sentences from the paper verbatim onto a bullet slide — a bullet is a fragment, not a
sentence.

**Formal boxes are reused near-verbatim.** `defbox`/`thmbox`/`propbox` content is
usually already slide-length. Copy it with only light trimming (drop subordinate
clauses that add precision but not meaning for a spoken lecture). Keep the box title
(e.g. "Theorem 5.2 — Bayes' Rule") so the slide stays traceable to the paper.

**Proofs are one-sentence sketches, not derivations.** Never reproduce a full proof on
a slide. If the paper's proof sketch is short (1–2 sentences), place it as plain text
below the `thmbox`/`propbox` on the same frame. If it is longer, compress to a single
sentence naming the proof strategy (e.g. "Proof idea: backward induction on the game
tree.") or omit it and refer to the reference paper.

**Examples are trimmed to the punchline.** For a worked `exbox`, keep the setup and
the final numeric/symbolic result. Drop intermediate algebra unless it fits in 3–4
lines total. If a table or short computation is compact (like a 4-column array), keep
it whole — it is already slide-sized.

**Intuition boxes are reused near-verbatim.** They are already written in direct,
spoken-register prose ("you", active voice) — this is exactly lecture register. Trim
only if longer than ~5 lines at slide font size.

**Remarks are optional.** Include a `rembox` frame only if the remark is load-bearing
(e.g. it previews the next section). Cosmetic asides are dropped.

**Length budget per section**: 3–6 frames — typically one motivation-bullets frame,
one formal frame per major def/theorem (cap at 2), one example frame, one intuition
frame. If a section in the reference has 4+ boxes of the same type, pick the 1–2 most
important and merge or drop the rest — do not create a 10-slide mega-section. If a
section is very thin (just one short defbox and a one-line intuition), merge its
content onto a single frame rather than forcing artificial padding.

**Overflow.** If a frame's content still overflows visually, shorten the text first;
only as a last resort reduce to `\footnotesize` within that frame's box. Do not use
`[allowframebreaks]` — it fights the "simple and usable" goal of the template.

## Step 5 — Assemble the Deck

Structure, in order:
1. **Title frame** (`\titlepage`): title = the reference's title; subtitle = "Lecture
   Slides"; author/institute left as placeholders unless the user specifies them;
   date = today via `\today` unless the user specifies otherwise.
2. **Outline frame**: `\tableofcontents`.
3. For each retained `\section{}` from the reference, in the same order: the automatic
   section-divider slide (from `\AtBeginSection`, nothing to write by hand) followed by
   its 3–6 content frames per Step 4.
4. **Optional closing "Further Reading" frame**: 3–5 entries condensed from the
   reference's Further Reading section, bullet form (title + one clause), only if that
   section exists and has content worth pointing to.
5. **Thank-you frame**: reuse the template's closing frame as-is.

## Step 6 — Write and Compile

1. Create `topics/<dir>/slides/` if it does not exist.
2. Write the deck to `topics/<dir>/slides/main.tex` (matches the repo's existing
   `reference/main.tex` naming convention — do not use a topic-slug filename here).
3. If `topics/<dir>/slides/main.tex` already exists, check `git status` on it first;
   if it has uncommitted changes, warn the user before overwriting.
4. Run `pdflatex -interaction=nonstopmode main.tex` three times from inside
   `topics/<dir>/slides/` to stabilize the table of contents and section navigation.
5. Check the log for fatal errors (undefined control sequences, missing `$`, etc.).
   Fix and recompile. Overfull hbox/vbox warnings are acceptable.
6. Report to the user: number of sections covered, total frame count, and the output
   paths (`slides/main.tex`, `slides/main.pdf`).

---

## Quality Checklist

Before presenting the deck, verify:

- [ ] Style loaded via `\usepackage{.../beamer-style}` (fonts/colors untouched, no
      preamble copy-pasted)?
- [ ] `\author{~}` / `\institute{~}` used instead of empty braces if left blank?
- [ ] Every retained reference section has its own divider slide plus 3–6 content
      frames — no section skipped without reason, no section bloated past 6 frames?
- [ ] Appendix-style reference sections (Prerequisites, Proofs, Glossary, Further
      Reading) excluded from the section flow?
- [ ] No frame has more than one major box unless both are trivially short?
- [ ] No full derivations or multi-step proofs pasted onto a slide?
- [ ] Box titles preserved so each slide is traceable back to the reference?
- [ ] Compiles cleanly (no fatal LaTeX errors), 3 pdflatex passes run?
- [ ] Output lives at `topics/<dir>/slides/main.tex` and `topics/<dir>/slides/main.pdf`?

---

## Example Invocation

```
User: Make slides for decision theory.

Agent:
1. Resolves "decision theory" -> topics/02-decision-theory (fuzzy match).
2. Confirms topics/02-decision-theory/reference/main.tex exists.
3. Loads the style with `\usepackage{../../../beamer-style}`.
4. Parses the reference's 15 sections, drops none (no appendix sections present
   in this particular reference), condenses each into 3-6 frames.
5. Assembles topics/02-decision-theory/slides/main.tex.
6. Compiles three times.
7. Reports: 15 sections, ~58 frames, paths to .tex and .pdf.
```
