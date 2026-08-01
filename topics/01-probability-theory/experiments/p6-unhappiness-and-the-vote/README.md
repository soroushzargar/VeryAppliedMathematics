# P6 — Unhappiness and the Vote

An empirical investigation for Lecture 1 (Probability and Statistics), built
entirely from concepts that appear in the lecture slides.

**Question.** When a country grows less happy, do voters turn to the right — or
just against whoever is in charge?

**Answer, in one line.** Against whoever is in charge. Governments lose about
3.6 percentage points more vote share when wellbeing has fallen; parties of the
right gain nothing.

---

## Read in this order

| File | What it is |
|---|---|
| [`docs/01-studies.md`](docs/01-studies.md) | The published work this sits on: what is already known and what is still open |
| [`docs/02-problems.md`](docs/02-problems.md) | The two rival hypotheses, the estimands, and the analysis plan — written before running anything |
| [`outputs/REPORT.md`](outputs/REPORT.md) | The results, in four layers: plain language, statistics, computation, and what cannot be concluded |
| [`metadata/`](metadata/) | Sources, data dictionary, provenance, exclusions |

## Reproduce

```bash
python3 src/00_acquire.py       # clone both public sources into data/raw/
python3 src/01_build_panel.py   # raw -> data/processed/elections_panel.csv
python3 src/02_analyse.py       # -> outputs/tables/*.csv and outputs/analysis_log.txt
```

Requires `pandas` and `numpy`. Nothing else: every statistic is implemented
directly from the lecture's formulas, so each number can be traced to a slide.
Raw data is not committed — `00_acquire.py` fetches it and records the exact
commit of each source in `metadata/provenance.json`.

## Sample

175 national parliamentary elections, 31 European countries, 1976–2016. Built by
joining ParlGov (elections, cabinets, party families) to Eurobarometer life
satisfaction — the same two ingredients used by Ward (2020), whose result this
recovers with much blunter tools.

## Lecture concepts exercised

| Concept | Where it appears |
|---|---|
| Conditional probability, independence (§3) | The whole design: P(outcome \| wellbeing fell) |
| CLT and the normal approximation (§7) | Every interval and test |
| Bayes' theorem (§8) | How diagnostic an election result is about the national mood |
| Confidence intervals (§11.2) | Base rates and differences |
| Bootstrap (§11.3) | Resampling countries, not elections |
| Hypothesis testing, p-values (§13) | Two-proportion and two-mean z-tests |
| Type II error and power (§14) | The minimum detectable difference, computed first |
| A/B testing sample size (§16.2) | The same formula, inverted for Δ |
| Multiplicity, p-hacking (§17) | A 54-cell forking grid with Bonferroni and BH |

## The three things worth showing a class

1. **The base rate.** Incumbents lost vote share in 130 of 175 elections. Most of
   what looks like a signal is just the cost of governing.
2. **Dichotomisation destroyed the finding.** The same question on the same data
   gives p = 0.244 as a yes/no outcome and p = 0.015 as a magnitude.
3. **The forking grid produced exactly as many "discoveries" as noise predicts** —
   2 observed, 2.7 expected — and none survived correction.
