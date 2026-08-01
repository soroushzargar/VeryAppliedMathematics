# The Problems

Written **before** the analysis was run. The primary specification here is the
one implemented in `src/02_analyse.py`; anything added later is marked
exploratory in the report.

---

## 0. The informal belief

> *"If the economy starts to make people unhappy, they tend to vote more for
> conservatives."*

This is a reasonable thing to believe and a common thing to read. It is also, as
stated, **two claims wearing one sentence**, and the two make different
predictions. Separating them is the whole point of the exercise.

---

## 1. The two rival hypotheses

Let an *election* be the unit of observation: one national parliamentary election
in one country, with a preceding election to compare against.

> **H_incumbent.** When national wellbeing has fallen in the run-up to an
> election, the parties in government lose vote share relative to the previous
> election, regardless of their ideology.

> **H_right.** When national wellbeing has fallen, parties of the right gain vote
> share relative to the previous election, regardless of who was in government.

They coincide whenever the outgoing government is left-of-centre — which is the
likeliest reason the belief feels well supported by memory. They **diverge**
when the outgoing government is right-of-centre: H_incumbent predicts the right
loses, H_right predicts it gains.

That divergence is the study.

---

## 2. Estimands

For each hypothesis the target quantity is a **difference of two conditional
probabilities**, defined over the population of European parliamentary elections
1976–2016 for which Eurobarometer wellbeing data exists.

**Primary estimand 1 (H_incumbent):**

    Δ_inc = P(incumbent lost vote share | wellbeing fell)
          − P(incumbent lost vote share | wellbeing rose)

**Primary estimand 2 (H_right):**

    Δ_right = P(right gained vote share | wellbeing fell)
            − P(right gained vote share | wellbeing rose)

**Stratified estimand (the decisive one):** Δ_right computed separately for
elections where the outgoing government was left-of-centre and where it was
right-of-centre. Under H_right, both should be positive. Under H_incumbent,
Δ_right should be positive only in the left-incumbent stratum and negative in
the right-incumbent stratum.

---

## 3. Operationalisation

| Concept | Measure | Source |
|---|---|---|
| Wellbeing | Share of respondents reporting they are happy, national, annual | Eurobarometer via OWID |
| "Wellbeing fell" | happy(t−1) < happy(t−3), where t is the election year | derived |
| Incumbent | Parties flagged `cabinet_party = 1` in the most recent cabinet that began before the election date | ParlGov `view_cabinet` |
| "Incumbent lost" | Combined vote share of those parties at t is below their combined share at t−1 | ParlGov `view_election` |
| Right party | ParlGov family ∈ {Conservative, Right-wing} | ParlGov `view_party` |
| "Right gained" | Combined right vote share at t exceeds that at t−1 | derived |
| Incumbent's ideology | Vote-weighted mean of ParlGov `left_right` over governing parties, threshold 6.5 | derived |

**Why t−1 versus t−3.** Using the election year itself would contaminate the
exposure with the campaign and the result. Three years is roughly one
inter-election interval, so the comparison spans a government's working life.

---

## 4. What kind of question is this?

**Associational, not causal.** There is no randomisation and no identification
strategy. We can say whether unhappy periods and government losses coincide more
often than chance would produce; we cannot say unhappiness *caused* the losses.
Three specific reasons, all live:

1. **Reverse causality.** An unpopular government can make people report lower
   life satisfaction, not only the other way round.
2. **Common causes.** A recession moves both wellbeing and votes; wellbeing may
   be a symptom rather than a channel.
3. **Ecological inference.** These are country-level aggregates. Even a perfect
   country-level association would not establish that the individuals who became
   unhappy are the individuals who switched votes.

The report must therefore never use causal verbs for these results.

---

## 5. What would count as an informative answer

| Result pattern | Reading |
|---|---|
| Δ_inc > 0, Δ_right ≈ 0 | The literature's account; the informal belief is a conflation |
| Δ_inc > 0, Δ_right > 0 in both strata | Genuine independent right-ward shift; the belief holds |
| Δ_right > 0 only when incumbent is left | H_right is H_incumbent in disguise |
| Both ≈ 0 | Either no large effect, or the design is too blunt — power decides which |

The fourth row is the one to be careful about, which is why the power
calculation is done first and reported before any result.

---

## 6. Pre-specified analysis plan

1. Report base rates for all three binary variables with CLT confidence intervals.
2. Compute the minimum detectable difference from the lecture's own sample-size
   formula, **before** looking at any test result.
3. Two-proportion z-tests for Δ_inc and Δ_right, with country-clustered bootstrap
   confidence intervals.
4. The stratified cross-tab by incumbent ideology.
5. The Bayes inversion: P(wellbeing fell | incumbent lost), to show how
   diagnostic an election result actually is.
6. A deliberate forking grid — comparison windows × thresholds × right-definitions
   × sample restrictions — with Bonferroni and Benjamini–Hochberg applied, to
   measure how much apparent significance this question can manufacture.

Resampling unit for every bootstrap is the **country**, not the election.

---

## 7. Known limits, stated in advance

- **Underpowered by construction.** With n = 175 the design sees only large
  differences. A null is uninformative about small effects.
- **No financial-crisis indicator**, so Funke et al.'s claim is not being tested.
- **Coalition ambiguity.** "The incumbent" is a set of parties, and junior
  partners are treated identically to the prime minister's party.
- **Party dissolution.** A governing party that stops contesting elections shows
  a mechanical fall to zero. Counted, flagged, and used as a robustness fork.
- **Eurobarometer is a survey**, with its own sampling error, treated here as if
  measured exactly.
