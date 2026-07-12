---
name: tutorial-generator
description: >
  Generate a comprehensive, self-contained tutorial paper in LaTeX (PDF + source) on any
  technical topic. Produces a 25–40 page academic monograph that is simultaneously
  mathematically rigorous and deeply intuition-oriented, following the "Theory & Intuition"
  style anchor developed for the Game Theory & Mechanism Design monograph.
  Trigger on phrases like "make a tutorial on X", "generate a paper on X",
  "write an intro paper on X", "comprehensive introduction to X", "tutorial PDF for X",
  or any request to produce a self-contained educational document on a technical topic.
  Always produces both the .tex source and a compiled .pdf.
---

# Tutorial Generator

Produce a comprehensive LaTeX tutorial paper on a given technical topic.
The output is a 25–40 page academic monograph that gives a reader with solid
undergraduate mathematics the full journey: from zero background to genuine
understanding of both theory and modern research frontier.

---

## Input

- **Topic**: The subject of the tutorial (e.g., "game theory and mechanism design",
  "optimal transport", "spectral graph theory", "information theory").
- **Target audience** (optional): Default is "strong undergraduate / early graduate".
  Can be adjusted to "advanced graduate" (more proofs, less motivation) or
  "broad technical" (more intuition, lighter formalism).
- **Depth** (optional): `standard` (25–35 pages) or `deep` (35–50 pages with more appendices).
- **Output path** (optional): Where to write the files. Default: `/mnt/user-data/outputs/`.

---

## Environment Detection

Before starting, determine the runtime environment:

- **Claude.ai (chat) with computer use**: Use `bash_tool` and `create_file` to write
  LaTeX source, then compile with `pdflatex` in `/home/claude/`. Present via
  `present_files`.
- **Claude Code (terminal)**: Write files directly to the specified output path.
  Compile with `pdflatex`. Run three passes for stable TOC and hyperlinks.

In both cases: run `pdflatex` **three times** to stabilize TOC, cross-references,
and hyperlinks.

---

## Process

### Step 1 — Topic Decomposition

Parse the topic into:

1. **Core concept cluster**: What are the 2–4 foundational ideas that everything else
   builds on? These become the first chapters.
2. **Standard theory layer**: What is the established, well-understood body of theory
   that any serious practitioner must know? These become the middle chapters.
3. **Advanced / modern layer**: What are the topics that distinguish a genuine expert
   from someone who read a textbook? These become the later chapters.
4. **Research frontier**: What are the active open problems and recent directions?
   This becomes the final chapter and shapes appendix content.

Produce a proposed chapter outline in chat and confirm with the user if the topic
has ambiguity or if they want a particular emphasis. If the topic is clear and
standard, proceed directly.

**Chapter count**: Aim for 12–18 chapters for a standard depth document. Never fewer
than 10 (too shallow) or more than 20 (too fragmented).

---

### Step 2 — Load the Style

The style lives in a single reusable package at the project root:
`{project_root}/monograph-style.sty`

Do not copy a preamble into the new document. Instead, load the style with
`\usepackage{...}`, using a relative path from the new file back to the project
root (e.g. `../../../monograph-style` for a file at `topics/<topic>/reference/main.tex`).
Then set the two per-document hooks:
- `\hypersetup{pdftitle={...}}` — the actual topic title, called *after* `\usepackage`.
- `\renewcommand{\MonographHeaderTitle}{...}` — the running header text.

```latex
\documentclass[11pt,a4paper,oneside]{article}
\usepackage{../../../monograph-style}
\hypersetup{pdftitle={My Topic: Reference Notes}}
\renewcommand{\MonographHeaderTitle}{My Topic}

% Document-specific macros (notation not already provided by the style) go here.
\newcommand{\calF}{\mathcal{F}}

\begin{document}
...
```

Do not modify `monograph-style.sty` itself for a single document — it is shared
across every topic. If a document needs a macro the style doesn't define, add the
macro locally in the document, not by editing the shared style (unless the macro
is truly generic and should apply to all future documents too).

The style defines the six box types:
```
defbox   → Definitions       (navy left bar)
thmbox   → Theorems/Lemmas  (pine/green left bar)
propbox  → Propositions      (wine/red left bar)
exbox    → Examples          (gold left bar)
intbox   → Intuition boxes   (plum/purple left bar)
rembox   → Remarks/Caveats   (slate left bar)
```

---

### Step 3 — Write Each Chapter

For every chapter, follow the **Three-Block Pattern** exactly:

```
[Motivation paragraph]     → Plain prose. Problem this concept solves.
                              No formalism. One paragraph, 3–6 sentences.

[defbox or thmbox]        → The precise mathematical statement.
                              No prose inside the box beyond what is
                              necessary for the statement.

[Proof sketch]            → Plain text below the box. Ends with \hfill$\square$.
                              One sentence naming the strategy, then key steps.

[exbox]                   → Fully worked concrete example. Show every step.

[intbox]                  → Informal explanation of WHY. Analogies, stories,
                              what to visualize. Ends with one-sentence takeaway.
```

Not every block appears in every section — see the rules below for which to include
when. But the ORDER is always: Motivation → Formal → Example → Intuition.
Never swap this order.

#### Chapter Writing Rules

**Rule 1: Why-First.**
Every section and every concept opens with a motivation paragraph BEFORE
any definition or theorem. The motivation answers: "what problem does this solve
and why can't we solve it with what we already have?"

**Rule 2: Formal Precision.**
Definitions must be mathematically precise. Use:
- `\boldsymbol{x}` for vectors and matrices
- `\mathcal{T}, \mathcal{A}` for sets and spaces
- `\mathbb{R}, \mathbb{E}` for number sets
- `\defeq` for definitional equality
- `\bs{sigma}_{-i}` for "others" notation (subscript $-i$)
Never sacrifice precision for readability — add an intuition box instead.

**Rule 3: Proof Sketches in Body.**
Every theorem gets a proof sketch directly below the thmbox, in plain text.
The sketch must: (a) name the proof strategy in one sentence, (b) state the
key steps or chain of reasoning, (c) end with `\hfill$\square$`.
Full proofs go in Appendix B inside propbox environments.

**Rule 4: Worked Examples.**
Every major concept needs a fully worked example in an exbox. "Fully worked"
means: state the specific instance, show every computation step, give the
numerical or symbolic answer. Do not say "it is easy to verify that..."

**Rule 5: Every Theorem Gets an Intuition Box.**
After the proof sketch, every theorem that is not completely elementary
must have an intbox explaining what the theorem actually says in words,
why it is surprising or non-obvious, and what the reader should visualize
or remember. Intuition boxes speak directly to the reader: use "you" and
active voice.

**Rule 6: Negative Results get propbox.**
Impossibility theorems, hardness results, lower bounds, and "you cannot have
X and Y simultaneously" results go in propbox (wine/red). This signals: something
fails here, pay attention.

**Rule 7: Caveats and Connections get rembox.**
If a theorem has important limitations, edge cases, or connections to other
fields that are relevant but not central, put them in a rembox after the intbox.
Use rembox sparingly: at most one per section.

---

### Step 4 — Chapter Coverage Standard

Each chapter should follow this density:

| Chapter type           | defbox | thmbox | exbox | intbox | Approx pages |
|------------------------|--------|--------|-------|--------|--------------|
| Foundational (Ch. 1–3) | 2–3    | 1–2    | 2–3   | 2–3    | 2.5–3.5      |
| Core theory (Ch. 4–10) | 1–2    | 1–3    | 1–2   | 1–2    | 2–3          |
| Advanced (Ch. 11–15)   | 1      | 1–2    | 1     | 1–2    | 1.5–2.5      |
| Frontiers (last ch.)   | 0      | 0      | 0     | 1      | 1–1.5        |

Thin chapters (< 1.5 pages) should be merged with adjacent chapters.
Chapters exceeding 4 pages should be split.

---

### Step 5 — Mandatory Appendices

Every tutorial must end with exactly three appendix sections:

**Appendix A — Mathematical Prerequisites**
- The theorems, lemmas, and background facts cited in the main text but not proved there.
- Typical contents: fixed-point theorems, key inequalities, LP duality, concentration
  bounds, spectral facts — whatever is specific to the topic.
- Each in a thmbox, with a one-sentence proof sketch.

**Appendix B — Proofs of Main Theorems**
- Full proofs of 2–4 key theorems from the main text, too long for the body.
- Each in a propbox with title "Full Proof — [Theorem Name]".
- These are the proofs that a reader would want to check carefully.

**Appendix C — Glossary**
- A tabularx table, two columns: Term (bold) and Definition.
- Every term that appears in a defbox in the main text gets an entry.
- One-sentence definitions. Listed in order of first appearance.
- Include: the standard notation used for each term.

**Further Reading** (not a numbered appendix, just a section after)
- Organized by level: Introductory, Intermediate, Advanced.
- 4–8 entries per level.
- For each: full title, authors, publisher/venue, and one sentence on what it adds.

---

### Step 6 — Prose Style Specification

This governs how sentences and paragraphs are written throughout:

**Sentence-level rules:**
- Vary sentence length. Technical writing that uses only long sentences becomes
  numbing; only short sentences becomes choppy. Alternate.
- Never start a sentence with "It is easy to see that..." or "Clearly...".
  If something is easy to see, just show it. If it takes a paragraph, show that.
- Avoid passive voice in motivation and intuition sections. Use it only in proofs
  where it is conventional ("is given by", "is defined as").
- Every paragraph has one topic sentence. The rest of the paragraph develops
  only that topic.

**Transitional logic between sections:**
- The last sentence of each chapter should prepare the reader for the next.
  One sentence: "This motivates the question of X, which we address in the
  next section." Never end a chapter mid-thought.

**Intuition box prose:**
- Speak directly: "The key insight is..." / "Think of it this way..." / "You
  are essentially doing X."
- Use concrete analogies when possible. If the analogy is imperfect, say so.
- End every intbox with a single-sentence takeaway: the one thing to remember.

**What to avoid:**
- LaTeX formulas in motivation paragraphs (before the defbox). The first
  paragraph of every section is formula-free.
- Pasting proofs into motivation paragraphs.
- Using "obviously", "trivially", "it follows immediately".
- Forward references in the first two chapters ("as we will see in Chapter 7...").

---

### Step 7 — Title Page, Abstract, TOC

**Title page** (the `titlepage` environment is document content, not part of
`monograph-style.sty` — copy the concrete `\begin{titlepage}...\end{titlepage}`
block from `{skill_dir}/templates/monograph_preamble.tex` into the new document
and edit the text):
- Two gold rules top and bottom
- Vertical gold sidebar
- Title in large navy bold
- Subtitle in large slate italic
- One-sentence description below (the problem the document solves)
- Date

**Abstract** (7–10 sentences):
- Sentence 1–2: What is this document about? What problem does it address?
- Sentence 3–4: What prior knowledge is assumed? What will the reader be able
  to do after reading?
- Sentence 5–6: What is the arc of the document? (Key topics in order.)
- Sentence 7–8: What distinguishes this treatment? (Mathematical rigor +
  intuition, self-contained, covers frontier X.)
- Sentence 9–10: Optional: what is NOT covered and why.

**Table of Contents:**
Always include. Sections and subsections appear; subsubsections are suppressed
in the TOC (use `\setcounter{tocdepth}{2}`).

---

### Step 8 — Compile and Deliver

1. Write the complete `.tex` file to disk.
2. Run `pdflatex -interaction=nonstopmode {filename}.tex` three times.
3. Check for fatal errors in the log. If any: diagnose and fix, then recompile.
4. Minor Overfull hbox warnings (< 20pt) are acceptable — the preamble sets
   `\hfuzz=15pt` and `\emergencystretch=1.5em` to suppress most.
5. Copy `.tex` and `.pdf` to the output path.
6. Present both files to the user.

**Naming convention**: `{topic-slug}.tex` / `{topic-slug}.pdf`
where the slug is lowercase, hyphenated, no special characters.
Examples: `game-theory.pdf`, `optimal-transport.pdf`, `spectral-graph-theory.pdf`.

---

## Writing Quality Checklist

Before presenting output, verify:

- [ ] Every section opens with a motivation paragraph (no formula in first sentence)?
- [ ] Every key definition is in a defbox with precise notation?
- [ ] Every theorem has a proof sketch ending in $\square$?
- [ ] Every theorem has an intbox explaining why it matters?
- [ ] Every major concept has a fully worked exbox?
- [ ] Intuition boxes use "you" and active voice?
- [ ] No forward references in first two chapters?
- [ ] Three appendices (Prerequisites, Proofs, Glossary) present?
- [ ] Further Reading section with introductory/intermediate/advanced tiers?
- [ ] Compiled successfully (PDF exists and has expected page count)?
- [ ] Both .tex and .pdf presented to user?

---

## Behavioral Rules

- **Never truncate.** A tutorial that covers 6 out of 14 planned chapters is a
  failure. Write every planned chapter, even if some are short.
- **Never sacrifice precision for brevity.** If a definition needs three lines,
  give it three lines. The intbox is where you compress; the defbox is where
  you are exact.
- **Never skip the intuition box for a hard theorem.** The harder the theorem,
  the more essential the intuition box.
- **The chapter outline is a contract.** If you propose 14 chapters and the user
  confirms, deliver 14 chapters. Flag to the user before omitting any chapter.
- **If a topic has competing definitions** (e.g., different conventions in
  different communities), pick the most standard one, state it precisely, and add
  a rembox noting the alternative.
- **If you are uncertain about a technical fact**, say so in a rembox rather than
  asserting confidently. Intellectual honesty is part of the style.

---

## Style Anchor Reference

The visual design is fully specified in:
`{project_root}/monograph-style.sty`

That file is the authoritative source for:
- Fonts: `mathpazo` (Palatino), 11pt, `\linespread{1.08}`
- Margins: 3cm top/bottom, 3.2cm left/right
- Colors: navy(15,40,80), gold(180,140,50), slate(70,90,110), pine(30,90,60),
  wine(120,30,50), plum(80,40,100), and their tints
- Box styles: all six tcolorbox environments
- Section formatting: gold left bar + navy underrule for sections;
  slate bold for subsections
- Header: italic slate title left, page number right, gold rule
- TOC: navy bold for sections, slate for subsections
- Notation: `\bs{}` for vectors, `\mathcal{}` for sets, `\defeq` for definitions

**Do not reinvent the style.** Load it with `\usepackage{...}`; never paste its
contents into a document.

---

## Example Invocation

```
User: Make a tutorial on optimal transport.

Agent:
1. Plans chapters: Wasserstein distance, Kantorovich duality, Brenier's theorem,
   discrete OT and the transportation polytope, entropic regularization and Sinkhorn,
   gradient flows, applications (domain adaptation, generative models), open problems.
2. Confirms outline (or proceeds if clear).
3. Loads the style with `\usepackage{../../../monograph-style}`.
4. Writes optimal-transport.tex chapter by chapter.
5. Compiles three times.
6. Presents optimal-transport.pdf and optimal-transport.tex.
```

---

## Notes on Topic Families

Different topic families tend to have different structural emphasis:

| Topic family          | Emphasis                          | Common box ratio         |
|-----------------------|-----------------------------------|--------------------------|
| Pure math             | More proofs, fewer examples       | defbox=thmbox > exbox    |
| Applied math / ML     | Balance; many worked examples     | All six roughly equal    |
| CS theory             | Algorithms in exbox; formal def   | defbox=thmbox; exbox heavy|
| Economics / GT        | Intuition-heavy; game examples    | intbox=exbox heavy       |
| Statistics            | Estimation examples; proof detail | thmbox=exbox; intbox key |

Calibrate accordingly, but never eliminate any box type entirely.