# Unhappiness and the Vote — Results

**Sample:** 175 national parliamentary elections, 31 European countries, 1976–2016.
**Sources:** ParlGov (elections, cabinets, party families) and Eurobarometer life
satisfaction via OWID. Both downloaded and inspected; commits recorded in
`metadata/provenance.json`.
**Reproduce:** `python3 src/00_acquire.py && python3 src/01_build_panel.py && python3 src/02_analyse.py`
Full console output in `outputs/analysis_log.txt`.

---

## Executive summary

The requested hypothesis — unhappiness makes people vote conservative — **finds no
support in this data**. The point estimate runs in the opposite direction and is
indistinguishable from zero on every measure tried.

The literature's hypothesis — unhappiness makes people vote against *whoever is in
charge* — **does find support**, but only once the analysis stops throwing away
information. Governments lose an average of **8.0 percentage points** of vote share
when wellbeing has fallen, versus **4.4 points** when it has risen: a gap of
**3.6 points**, with a country-clustered 95% interval of **[−6.9, −0.6]** that
excludes zero.

The single most important number in the study is neither of those. It is that
**incumbents lost vote share in 130 of 175 elections (74%)** regardless of the
national mood. Governing costs votes; unhappiness adds to the bill.

---

## Layer 1 — What this says in plain language

Across forty years of European elections, being in government is expensive. Three
times out of four the parties in power came out of an election with a smaller share
of the vote than they went in with, whether or not the country had grown less happy.

When the country *had* grown less happy, the loss was bigger — roughly four points
bigger on average, which is a large amount in a European party system. So the mood
of a country does show up in its election results.

What does **not** show up is the ideological part of the claim. Parties of the right
did not do better when people were unhappier. They did very slightly *worse*, by an
amount too small to distinguish from chance. The pattern holds whether the outgoing
government was left-wing or right-wing.

The most likely reason the original belief feels true: for most of the period in
question, and in most of the cases people remember, the government being punished
happened to be on the left. Punishing a left government looks exactly like a shift
to the right, but it is a different mechanism, and it predicts something different
next time.

---

## Layer 2 — The statistical result

### Base rates

| Quantity | Count | Proportion | 95% CI |
|---|---|---|---|
| Wellbeing fell before the election | 87/175 | 0.497 | [0.423, 0.571] |
| Incumbent parties lost vote share | 130/175 | **0.743** | [0.678, 0.808] |
| Right parties gained vote share | 85/175 | 0.486 | [0.412, 0.560] |

Mean change in incumbent vote share across all 175 elections: **−6.19 pp**
(sd 10.1, median −3.70).

### What the design could detect, computed before looking

Using §16.2 inverted for Δ, at α = 0.05 and power 0.80:

| Outcome | Base rate | Minimum detectable difference |
|---|---|---|
| Incumbent loses | 0.743 | **18.5 pp** |
| Right gains | 0.486 | **21.2 pp** |

Any true difference smaller than this is invisible. This is stated first
deliberately: it determines what a null result is allowed to mean.

### Primary analyses (pre-specified)

| Hypothesis | P(· \| fell) | P(· \| rose) | Difference | z | p | Bootstrap 95% CI |
|---|---|---|---|---|---|---|
| **H_incumbent** — incumbent loses | 0.782 (n=87) | 0.705 (n=88) | **+0.077** | +1.17 | 0.244 | [−0.045, +0.200] |
| **H_right** — right gains | 0.448 (n=87) | 0.523 (n=88) | **−0.074** | −0.99 | 0.324 | [−0.247, +0.101] |

Both are null on the pre-specified binary test. H_incumbent points the way the
literature predicts; H_right points the *opposite* way to the requested hypothesis.

### Secondary analysis — not pre-specified, exploratory

The binary test asks only *whether* the incumbent lost, discarding *how much*. With
the change in vote share as the outcome (two-sample z-test on means, §7/§11.2/§13):

| Outcome | Wellbeing fell | Wellbeing rose | Difference | z | p | Bootstrap 95% CI |
|---|---|---|---|---|---|---|
| **Incumbent parties** | −8.03 pp | −4.38 pp | **−3.65 pp** | −2.42 | **0.015** | **[−6.93, −0.56]** |
| Right parties (family) | +0.72 pp | +0.82 pp | −0.11 pp | −0.09 | 0.927 | [−2.29, +1.94] |
| Right parties (left-right score) | +1.84 pp | +0.30 pp | +1.54 pp | +1.33 | 0.185 | [−0.67, +3.74] |

The incumbent effect survives country-clustered resampling. The right-party effect
is absent under both definitions.

**This contrast is itself a finding about method, not about politics.**
Dichotomising the outcome cost most of the signal: p = 0.244 became p = 0.015 on the
same data and the same question. That is what §14 means by power, made concrete.
It is reported *alongside* the pre-specified test rather than in place of it,
because choosing the analysis after seeing which one worked is exactly the
behaviour §17 warns about.

### The decisive cross-tab

| Stratum | Outcome | P(· \| fell) | P(· \| rose) | Difference | p |
|---|---|---|---|---|---|
| Outgoing govt **left** of centre (n=127) | right gains | 0.469 | 0.556 | −0.087 | 0.328 |
| Outgoing govt **left** of centre | incumbent loses | 0.781 | 0.683 | +0.099 | 0.209 |
| Outgoing govt **right** of centre (n=48) | right gains | 0.391 | 0.440 | −0.049 | 0.732 |
| Outgoing govt **right** of centre | incumbent loses | 0.783 | 0.760 | +0.023 | 0.852 |

The test was built to catch H_right masquerading as H_incumbent. It finds nothing to
catch: the right does not gain under falling wellbeing in *either* stratum. The
incumbent penalty appears in both, larger where the government was left-wing. With
n = 48 in the right-incumbent stratum the minimum detectable difference is about
30 pp, so this stratum is close to uninformative on its own.

### The Bayes inversion — how much does an election result tell you?

| | Prior | Posterior | Likelihood ratio |
|---|---|---|---|
| P(wellbeing fell \| incumbent lost) | 0.497 | **0.523** | 1.11 |
| P(wellbeing fell \| right gained) | 0.497 | 0.459 | 0.86 |

Learning that a government lost vote share moves your belief about whether the
country had grown unhappier from 49.7% to 52.3%. That is **almost nothing** — a
likelihood ratio of 1.11 against the roughly 10-or-more needed before evidence
deserves the word "diagnostic".

This is the §8 lesson in its most useful form. Election results are treated in
public commentary as a readout of the national mood. As a signal about that mood,
this one is close to worthless — not because the association is absent, but
because the base rate of incumbents losing is so high that the result was
predictable either way.

### The forking grid

54 defensible analyses: 3 comparison windows × 3 thresholds × 3 outcome definitions
× 2 sample restrictions.

| | Count |
|---|---|
| Significant at p < 0.05, uncorrected | **2** |
| Expected false positives if nothing were real | **2.7** |
| Surviving Bonferroni (α = 0.00093) | **0** |
| Surviving Benjamini–Hochberg | **0** |

The two "significant" results sit in the most tuned corner of the grid — the widest
window (t−1 vs t−4) at the largest threshold — and the strongest of them
(diff = −0.190, p = 0.027) says the right gains *less* when wellbeing falls. So even
the p-hacked version of this analysis does not deliver the requested hypothesis.

Two hits where 2.7 were expected under a global null is the cleanest possible
illustration of §17: **this is what noise looks like**.

---

## Layer 3 — How it was computed

- `src/00_acquire.py` — clones both sources, records commit SHAs and retrieval date.
- `src/01_build_panel.py` — builds one row per election; counts every exclusion into
  `metadata/exclusions.csv`; runs validation checks.
- `src/02_analyse.py` — every statistic implemented from the lecture's formulas with
  no statistics library: Φ via `math.erf`, the pooled two-proportion z-test, the CLT
  interval, the §16.2 sample-size formula inverted for Δ, Bonferroni, Benjamini–Hochberg,
  and a bootstrap that resamples **countries** (10,000 draws, seed 20260801).

Resampling countries rather than elections matters: Greece contributes 17 elections
and Croatia 6, and elections within a country share an electorate, a party system and
a government sequence. Resampling elections would have produced falsely narrow
intervals.

---

## Layer 4 — What cannot be concluded

**This is association, not causation.** No randomisation, no identification strategy.
Unpopular governments may depress reported life satisfaction rather than the reverse,
and a recession moves both.

**Ecological inference.** These are country-level aggregates. Nothing here says the
individuals who became unhappier are the individuals who switched votes.

**A null is not an absence.** The design detects differences of roughly 18–21 pp on
the binary tests and nothing smaller. H_right returning null means *no large
ideological effect*, not *no effect*.

**We did not test Funke, Schularick & Trebesch.** Their claim is about **financial
crises** specifically, and about the far right; our data has no crisis indicator and
our window (1976–2016) contains few of them. A null here is not evidence against them.

**Known data problems, all recorded rather than silently fixed.** One election
(Croatia 2011) has party vote shares summing to 83% rather than ~100%. In 12
elections a governing party holding more than 1pp of the previous vote did not
contest again, producing a mechanical fall to zero — handled as a robustness fork
(`inc_clean`), which does not change the conclusions. Eleven elections lack a
left-right score for the government and are excluded from the stratified table only.
Eurobarometer's wording and coverage change over four decades and it is treated here
as if measured without error.

**The secondary analysis was chosen after seeing the primary one fail.** It is
theoretically motivated — Ward (2020) uses continuous vote share — but it was not
pre-registered here, and it should be read as the strongest defensible version of the
finding rather than as confirmation.

---

## What this recovers from the literature

Ward (2020) finds national wellbeing predicts **governing-party** vote share using
these same two data sources, with panel regression. Our much blunter method recovers
a weaker version of the same thing: −3.65 pp, clustered CI excluding zero. That
agreement is a sanity check on the simple method, not an independent confirmation.

And the requested hypothesis turns out to be, on this evidence, a conflation: what
looks like a shift to the right is a shift away from whoever was in power.

---

## Further questions this raises

1. Does the incumbent penalty scale with the *size* of the wellbeing drop, or is it a
   threshold effect? (Answerable within the toolbox by binning.)
2. Does the penalty differ between coalition and single-party governments? Lewis-Beck
   & Stegmaier predict it should — diluted responsibility, weaker punishment.
3. Does adding a financial-crisis indicator recover the Funke et al. result on this
   sample? This would require a crisis chronology we do not currently have.
