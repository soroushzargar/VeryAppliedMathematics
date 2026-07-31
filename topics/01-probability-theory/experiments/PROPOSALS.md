# Lecture 1 — Candidate Empirical Projects

Stage 0 (lecture analysis) + Stage 1 (candidate scenarios) for the
experiment-generator workflow, scoped strictly to `topics/01-probability-theory`.

Date of source verification: 2026-07-31.

---

## Part A — Stage 0: The Methodological Toolbox

Extracted from `slides/main.tex` (17 sections) and cross-checked against
`reference/main.tex`. This is the *boundary*: a project is in scope only if its
central claims can be defended with what is below.

### A.1 What the lecture gives us

| # | Concept | Operational capability it grants |
|---|---|---|
| 1 | Probability space, axioms, inclusion–exclusion | Framing events, sanity-checking rates |
| 2 | Frequentist interpretation, **LLN** | Justifying "relative frequency ≈ probability", error shrinking like σ/√n |
| 3 | Conditional probability, independence, chain rule | Subgroup reasoning; recognising when independence fails |
| 4 | Random variables, PMF/PDF/CDF, mean/variance/MGF | Describing a distribution rather than only its mean |
| 5 | Catalog: Bernoulli, Binomial, Geometric, **Poisson**, Uniform, Exponential, Gaussian; memorylessness | Choosing a generative model from a mechanism |
| 6 | **Markov, Chebyshev, Hoeffding** | Distribution-free thresholds and finite-n guarantees |
| 7 | **CLT**, Berry–Esseen caveat | Normal approximation for means/proportions; knowing when it fails (skew, heavy tails) |
| 8 | **Bayes' theorem**, law of total probability | Inverting conditioning; diagnosticity of evidence |
| 9 | **MLE**, consistency, Cramér–Rao | Estimating a parameter from data |
| 10 | **MAP**, Beta–Bernoulli conjugacy | Regularised estimation with a prior; small-sample sanity |
| 11 | **Confidence intervals**, **bootstrap** | Uncertainty for anything, closed form or not |
| 12 | **Calibration**, reliability diagrams, sharpness | Auditing any probabilistic claim |
| 13 | Hypothesis testing, test statistic, **p-value**, Neyman–Pearson | Testing a default explanation |
| 14 | **Type I/II error, power** | Sample-size reasoning; interpreting a null result |
| 15 | **e-values**, e-processes, Ville's inequality | Anytime-valid monitoring; combining evidence multiplicatively |
| 16 | **A/B testing**, two-proportion sample size | Designing a comparison; the role of randomisation |
| 17 | **FWER, FDR, Bonferroni, Benjamini–Hochberg**, forking paths | Surviving many tests honestly |

### A.2 What the lecture does *not* give us (out of scope unless flagged as an extension)

- Regression of any kind (linear, logistic, multilevel) — so **no "controlling for" covariates**.
- Correlation coefficients as an inferential tool (covariance is never developed).
- t-tests, χ², ANOVA, non-parametric rank tests (only z-tests are taught).
- Causal inference machinery: DiD, IV, matching, regression discontinuity.
- Time-series models (ARIMA, seasonality decomposition, autocorrelation testing).
- Machine learning, model selection, cross-validation.
- Conjugacies other than Beta–Bernoulli (e.g. Gamma–Poisson) — a *mild* extension,
  usable only if explicitly labelled as such.

### A.3 Consequences for project design

Three consequences follow, and they drive every proposal below:

1. **Binary and count outcomes are the sweet spot.** Bernoulli/Binomial/Poisson are
   fully developed; continuous multivariate structure is not.
2. **We can audit probabilistic claims better than we can explain them.** Calibration,
   coverage, error rates and multiplicity are the deepest tools in the box. Projects
   that *audit somebody else's probability statements* are far better fitted than
   projects that try to build a new predictive model.
3. **Causal language is off-limits except under randomisation.** Only §16 (A/B testing)
   licenses causal reading, and only via random assignment. Everything observational
   must stop at description and association.

### A.4 Ambiguities in the slides worth noting

- §12 defines calibration for a *binary* outcome. Applying it to interval forecasts
  (coverage of a 90% interval) is the natural generalisation and stays within the
  definition, since "the truth fell inside the interval" *is* a binary event. Used below.
- §16.2's sample-size formula assumes independent units; several natural applications
  (weekly epidemic data, districts) violate this. Where it appears below it is used for
  *design intuition*, with the dependence flagged.
- The slides teach Bonferroni and mention BH, but do not develop BH's assumptions.
  BH is used below as a labelled extension.

---

## Part B — Access reality check (honest statement)

This container's network policy blocks nearly all outbound hosts. What that means:

| Access path | Status | Evidence |
|---|---|---|
| `raw.githubusercontent.com`, `git clone` of public repos | **Works** | Cloned a 1,800-file repo; fetched a 681 KB RKI file |
| `api.github.com` general endpoints | Blocked (session scoped to this repo) | 403 with scoping message |
| `codeload.github.com` tarballs | Blocked | HTTP 403 |
| Zenodo, DWD, Open-Meteo, wahlrecht.de, bundeswahlleiterin.de | Blocked at the proxy | `CONNECT tunnel failed, 403` for each |
| Web *search* | Works | Used to confirm dataset existence and file names |

So: **P1 and P4 below were verified by actually downloading and inspecting the data.**
P2, P3, P5 rest on datasets whose existence, publisher, format and file names were
confirmed by search, but whose contents I have **not** inspected — they need either a
one-time manual download into the repo, or a session with a wider network policy.
Nothing below claims an inspection that did not happen.

---

## Part C — Stage 1: Five candidate projects

### P1 — Do epidemic forecasters keep their probabilistic promises?

**Motivating question.** Every Thursday, ECDC publishes forecasts of influenza-like-illness
incidence across EU/EEA countries from ~29 modelling teams, each as a full predictive
distribution. When a team says "90% chance next week's incidence lands between 800 and
2,400 per 100,000", does that happen 90% of the time? Public-health agencies act on these
numbers; nobody in the lecture audience has ever seen them audited.

**Empirical puzzle.** Forecast hubs publish accuracy scores (WIS), but a model can score
well while being systematically overconfident, and the *ensemble* is usually reported as
the headline product without a per-team calibration breakdown. Whether calibration
degrades with horizon, and whether the ensemble is better calibrated than its members, is
an open, checkable question.

**Unit of analysis.** forecast (team × origin_date × country × horizon × quantile level).

**Data — VERIFIED 2026-07-31.**

| Field | Value |
|---|---|
| Source | ECDC / ISI Foundation / LSHTM — RespiCast European Syndromic Indicators Forecasting Hub |
| Access | `git clone https://github.com/european-modelling-hubs/RespiCast-SyndromicIndicators` (public, cloned successfully) |
| Forecasts | `model-output/<team>/<origin_date>-<team>.csv`, **1,291 files across 29 teams** |
| Columns | `origin_date, target, target_end_date, horizon, location, output_type, output_type_id, value` (`output_type` ∈ {median, quantile}; ~23 quantile levels) |
| Truth | `target-data/latest-ILI_incidence.csv` (5,741 rows) and `latest-ARI_incidence.csv`; columns `target, location, truth_date, year_week, value, data_source` (ERVISS) |
| Coverage | Forecast origins 2024-10-23 → 2026-07-29; truth through 2026-W14; ~30 EU/EEA countries |
| Scoring | `model-evaluation/latest-forecast_scores.csv` exists — useful as a cross-check, **not** as our analysis |
| Licence | Public research hub, open repository |

**Genuine curation work.** Reading and concatenating 1,291 CSVs; reshaping long quantile
format into intervals; joining to truth on `(location, target_end_date)`; handling teams
that submit only some countries or some weeks; **a real trap I already hit: horizon 1 has
`target_end_date` *before* `origin_date`** (2025-03-26 origin → 2025-03-23 target), i.e.
horizon 1 is a *nowcast* of a week whose data was not yet published. Treating it as a
1-week-ahead forecast would silently flatter every team. Also: the truth file is the
*latest* revision, so forecasts are being graded against numbers that did not exist when
they were made.

**Toolbox usage.** Coverage indicator = Bernoulli (§5) → MLE p̂ = k/n (§9) → CLT-based CI
(§7, §11) → reliability diagram of nominal vs. empirical coverage (§12) → z-test of
H₀: coverage = nominal (§13) → power: how many forecast-weeks to detect a 10pp shortfall
(§14) → 29 teams × 4 horizons × several levels ⇒ **FWER/FDR** (§17) → block bootstrap over
weeks to respect autocorrelation (§11.3) → optional: an **e-process** monitoring one team
sequentially (§15), which is exactly the "peek anytime" use case.

**Inferential risks.** Forecasts for the same week are dependent across teams (shared
truth shock); weeks are autocorrelated; **missingness is not at random** (teams may skip
hard weeks); target revisions; the ensemble is not independent of members; different teams
cover different countries, so a naive pooled comparison confounds team with country mix.

**Not a reproduction?** The hub publishes WIS-based scores and there is a 2025 medRxiv
evaluation of the 2023/24 ensemble. I did not find a public per-team *interval-coverage*
audit across the 2024–2026 seasons framed as a calibration question. Novelty is modest and
should not be claimed; the *analysis* is nonetheless ours and genuinely open-ended.

**Feasibility:** access High · cleaning Medium-High · lecture fit **High** · interpretability High · social relevance High · failure risk Low.

---

### P2 — The garden of forking paths, run on the 2025 Bundestagswahl

**Motivating question.** Take the official district-level election results and the official
structural data on the same districts. How many "statistically significant findings" about
who votes for whom can an analyst manufacture in an afternoon, without lying once?

**Empirical puzzle.** Every election night produces confident claims of the form "party X
does better where Y is high". With ~50 structural variables, 8 parties, and several
defensible ways to split districts, the number of available tests is in the thousands. The
lecture's §17 predicts what happens; this project measures it on the actual data the
newspapers used.

**Design (this is what makes it a real study, not a demo).**
1. **Pre-register one hypothesis in writing before touching the data**, with its test and
   its α — e.g. "AfD Zweitstimme share is higher in districts above the median
   unemployment rate". Commit that file first.
2. Run it. Report it.
3. *Then* run the full grid deliberately: every structural variable × every party × three
   splitting rules (median split, top vs. bottom tercile, East/West-stratified).
4. Report the p-value histogram, the count of p < 0.05, what survives **Bonferroni**, what
   survives **BH**, and how the pre-registered result looks next to the harvest.

**Unit of analysis.** Wahlkreis (299 districts), cross-sectional, 2025.

**Data — existence confirmed by search, contents NOT inspected.**

| Field | Value |
|---|---|
| Source | Die Bundeswahlleiterin (federal election authority) |
| Results | `https://www.bundeswahlleiterin.de/bundestagswahlen/2025/ergebnisse/opendata/btw25/daten/` — `kerg.csv` / `kerg2.csv` (semicolon-separated, multi-row headers) |
| Structural data | `btw2025_strukturdaten.csv` — area, population, land use, housing, vehicles, business register, school leavers, childcare, regional accounts, employees, SGB II recipients, unemployment rate (source: Regionaldatenbank Deutschland) |
| Coverage | All 299 constituencies, election of 2025-02-23 |
| Licence | Official open data |

**Genuine curation work.** The `kerg` files are notoriously awkward (nested headers,
Erst/Zweitstimme × current/previous election, `Bundesgebiet`/`Land`/`Wahlkreis` rows mixed
in one file); joining to Strukturdaten on Wahlkreis number; handling districts where a
structural variable is missing or suppressed; deciding on the East/West classification.

**A methodological trap that must be handled honestly.** A district's vote share is not a
*sample* of its electorate — it is the whole population of voters there. So the classical
two-proportion test's null ("both groups drawn from the same population with sampling
error") does not describe the data-generating process. The defensible framing is to treat
the **299 districts as the units**: compare the *mean district-level vote share* between
the two groups of districts with a CLT-based two-sample z-test (n ≈ 150 per group). This
is within the toolbox and is the right null. Flagging this is part of the project's value.

**Toolbox usage.** CLT (§7), two-sample z-test on means/proportions (§13, §16), CI and
bootstrap (§11), Type I error and the 1−(1−α)^m compounding law (§14, §17.2),
Bonferroni and BH (§17), the forking-paths argument (§17 intuition).

**Inferential risks.** **Ecological fallacy** (district-level association says nothing
about individual voters — must be stated loudly and repeatedly); spatial dependence between
neighbouring districts; structural variables are heavily inter-correlated so tests are not
independent (Bonferroni still valid, BH's assumptions are not); East/West is a confounder
for nearly everything.

**Not a reproduction?** Election-vs-structure correlations are published every cycle. The
*object of study here is not the association but the multiplicity itself* — the harvest
rate of false positives on real data. That framing is what makes it non-derivative, and it
is exactly the "secondary application" already named in `plan.md`.

**Feasibility:** access High (two small CSVs, manual download) · cleaning Medium · lecture fit **High** · interpretability High · social relevance High · failure risk Low.

---

### P3 — Are German election polls as accurate as they claim to be?

**Motivating question.** This is the lecture's own opening question. A poll reports 35% with
a "margin of error of ±3 points". Across the last ~15 years of German federal and state
elections, how often did the final polls actually land within their stated margin — and if
they didn't, by what factor is real polling error larger than textbook sampling error?

**Empirical puzzle.** The ±3 figure comes from √(p(1−p)/n) — pure sampling error, assuming a
perfect random sample. Real polls also carry house effects, non-response bias, likely-voter
modelling and undecided allocation. The ratio of *observed* error variance to *theoretical*
sampling variance is a single, interpretable number (a design/total-error inflation factor)
that can be estimated by MLE and is rarely shown to a lay audience.

**Unit of analysis.** (institute × election) final poll, ideally the last poll released in
the 7 days before each election; the panel spans federal + 16 state elections.

**Data — existence confirmed, contents NOT inspected.**

| Field | Value |
|---|---|
| Polls | wahlrecht.de/umfragen — HTML tables per institute (Allensbach, Forsa, FGW, GMS, Infratest dimap, INSA, Yougov …), with field dates and sample sizes; federal and per-Land archives going back decades |
| Outcomes | Die Bundeswahlleiterin (federal) and the Landeswahlleiter offices (state elections) |
| Access | HTML scraping — no API. This is the heaviest acquisition lift of the five |

**Genuine curation work.** Scraping and normalising a dozen institute tables with
inconsistent layouts; harmonising party labels across two decades (PDS→Linke, AfD's
appearance, BSW's appearance, Piraten); matching each poll to the right election by field
date; handling "Sonstige"; missing sample sizes; deciding what counts as "the final poll".

**Toolbox usage.** Sampling distribution of a proportion and the CLT (§7); the textbook
CI and where ±3 comes from (§11); **MLE of a variance-inflation factor** k such that
observed error ~ N(0, k²·p(1−p)/n) (§9) — a genuine, non-trivial MLE on real data;
**calibration** re-read as "how often did the stated interval contain the truth" (§12);
z-tests for per-institute house effects (§13) across ~8 institutes ⇒ multiplicity (§17);
bootstrap over elections for the inflation factor's CI (§11.3); **Bayes/MAP** as an optional
capstone — how much should one new poll move your belief given a prior from the polling
average (§8, §10).

**Inferential risks.** Herding (institutes converge near the election, so errors are
correlated, not independent); selection of "the last poll"; non-independence of polls by the
same institute; parties near 5% behave differently (Sperrklausel); very small parties break
the normal approximation (Berry–Esseen caveat, §7 remark).

**Not a reproduction?** Polling-error post-mortems exist for single elections, and academic
work exists on US polling error. A pooled German federal + state estimate of the total-error
inflation factor, presented at lecture level, is not something I found publicly available —
stated as "I did not find an obvious prior analysis", not as a novelty claim.

**Feasibility:** access Medium (scraping, no API) · cleaning **High** · lecture fit **Very High** · interpretability High · social relevance High · failure risk Medium.

---

### P4 — Outbreak alarms: is disease surveillance Poisson, and how often would you cry wolf?

**Motivating question.** A public-health agency watches weekly case counts in 16 federal
states. It needs a rule: "sound the alarm when this week's count is unusually high." How do
you set that threshold — and how many false alarms per winter does each choice buy you?

**Empirical puzzle.** The textbook answer is Poisson: rare, independent events in a window,
so λ estimated from a baseline and an alarm when the count exceeds a Poisson tail quantile.
But infections are *contagious*, i.e. **not independent** — which is precisely the mechanism
assumption §5 asks us to interrogate. If the variance exceeds the mean, the Poisson-based
alarm threshold is systematically too low and the alarm rate explodes. This is checkable
directly on the data, and it is the single best real-world payoff of the lecture's
"match the mechanism to the distribution" message.

**Unit of analysis.** Bundesland × reporting week (× age group, optionally).

**Data — VERIFIED 2026-07-31.**

| Field | Value |
|---|---|
| Source | Robert Koch-Institut, statutory notifications under the Infektionsschutzgesetz |
| Access | `raw.githubusercontent.com/robert-koch-institut/...` (public; fetched successfully) |
| Influenza | `Influenzafaelle_in_Deutschland/IfSG_Influenzafaelle.tsv` — 681 KB, columns `Meldewoche, Region, Region_Id, Altersgruppe, Fallzahl, Inzidenz`, from **2020-W01** |
| RSV | `Respiratorische_Synzytialvirusfaelle_in_Deutschland/IfSG_RSVfaelle.tsv` — 3,721 rows, from 2023-W31, same schema |
| Supporting | `ARE-Konsultationsinzidenz` (963 KB), `SARI-Hospitalisierungsinzidenz` (199 KB) |
| Update | Weekly, Wednesday 00:00 data cut |

**Genuine curation work.** Reshaping long TSV to a state × week panel; parsing ISO week
strings and handling W53 years; separating the `Deutschland` aggregate rows from the state
rows (they are stacked in one file, easy to double-count); choosing a baseline period that
is not itself an epidemic; deciding how to treat the COVID-era collapse of influenza
notifications in 2020/21 — a definitional break, not a health miracle; joining population
denominators if working in incidence rather than counts.

**Toolbox usage.** Poisson from the mechanism (§5) and its **memorylessness/independence**
critique (§5 remark); **MLE of λ** on baseline weeks (§9); the variance-to-mean check as a
direct test of the model assumption (§4); **Chebyshev vs. Hoeffding vs. exact Poisson tail**
as three competing alarm thresholds (§6) — the one project where concentration inequalities
do real work rather than appearing as decoration; per-week hypothesis tests (§13);
**16 states × ~52 weeks = ~830 tests per season ⇒ FWER vs FDR** (§17), which is literally
the "how many false alarms" question; **power** — how large must an outbreak be before the
rule catches it (§14); **MAP with a prior on the baseline rate for small states**
(§10; requires Gamma–Poisson, a labelled mild extension); optional **e-process** for
sequential outbreak monitoring (§15), the honest version of "check every week".

**Inferential risks.** Reporting delay and backfill (recent weeks revise upward — a
just-published week looks artificially low); holiday effects on care-seeking and reporting;
strong seasonality means the baseline is not stationary; changing test availability and case
definitions over 2020–2026; small states have small counts where the normal approximation
fails; age-group breakdowns multiply the tests again.

**Not a reproduction?** Aberration detection (Farrington, EARS) is a mature field, and RKI
runs its own algorithms. We are not proposing to beat them — we are proposing to build the
*naive* rule the lecture's toolbox implies, measure its false-alarm rate honestly, and show
where the Poisson assumption breaks. The conclusion may well be "the textbook rule is
unusable", which §14 of the operating principles explicitly counts as a valid outcome.

**Feasibility:** access **High (verified)** · cleaning Medium · lecture fit **Very High** · interpretability High · social relevance High · failure risk Low.

---

### P5 — (lighter alternate) Are bookmakers' implied probabilities calibrated?

**Motivating question.** Betting odds are the most widely consumed probability statements in
the world. Are they calibrated — and does the Law of Large Numbers protect the bookmaker,
the bettor, or neither?

**Why it is included.** It is the one project where the lecture's **e-value = betting wealth**
intuition (§15) is literal rather than metaphorical, and where LLN, the gambler's fallacy and
Hoeffding bounds on a bankroll can all be shown on real data. Social relevance is lower than
P1–P4; treat it as a substitute, not an addition.

**Data.** football-data.co.uk publishes free per-season CSVs of match results with closing
odds from multiple bookmakers across European leagues. Existence is well established;
**not verified here** (host blocked), and it needs a manual download.

**Toolbox usage.** Odds → implied probability with the overround removed (§1 axioms, and a
nice normalisation exercise); reliability diagram (§12); LLN on cumulative bettor wealth
(§2); Hoeffding bound on how far a bankroll can plausibly drift (§6); e-process as the
skeptic's betting score (§15); multiplicity across bookmakers and leagues (§17).

**Feasibility:** access Medium · cleaning Low · lecture fit High · social relevance **Low-Medium** · failure risk Low.

---

## Part D — Decision matrix

Concept coverage (●● = the project's core, ● = meaningfully exercised):

| Lecture concept | P1 Forecasts | P2 Forking paths | P3 Polls | P4 Outbreaks | P5 Odds |
|---|:--:|:--:|:--:|:--:|:--:|
| LLN / frequentist meaning | ● | | ● | | ●● |
| Distribution catalog (Poisson etc.) | ● | | | ●● | |
| Concentration (Chebyshev/Hoeffding) | | | | ●● | ● |
| CLT + normal approximation | ● | ●● | ●● | ● | |
| Bayes / MAP / priors | | | ● | ● | ● |
| MLE | ●● | | ●● | ●● | |
| Confidence intervals | ●● | ● | ●● | ● | |
| Bootstrap | ● | ● | ● | | |
| **Calibration** | ●● | | ● | | ●● |
| Hypothesis testing / p-values | ● | ●● | ● | ●● | |
| Type I/II error, power | ● | ● | | ●● | |
| e-values | ● | | | ● | ●● |
| A/B testing, sample size | ● | ● | | | |
| **Multiplicity / p-hacking** | ● | ●● | ● | ●● | ● |
| Data reachable *in this container* | **yes** | no | no | **yes** | no |
| Matches an application already in `plan.md` | no | **yes** | **yes** | no | no |

**Recommendation (the choice is yours).**

- **Core three: P4 + P1 + P2.** P4 and P1 are verified-accessible and can start immediately;
  together they cover distributions, concentration, MLE, calibration, power and FDR. P2 adds
  the p-hacking centrepiece and needs only two small manual downloads.
- **Add P3 as the fourth** if you want the lecture's own motivating question answered on real
  data. It is the best-fitting project of the five and also the most expensive — the scraping
  and party-harmonisation work is real. Consider scoping it to federal elections only.
- **P5** only as a swap for P2 if you want the e-value material to land harder.

Coverage check for {P4, P1, P2, P3}: every row of the matrix is covered at ●● except
"A/B testing / sample size" (design-only, no randomised data available) and "Bayes/MAP"
(covered at ● via P3's capstone and P4's small-state prior). That is an honest gap to note,
not to paper over.

---

## Part E — Approval gate

Please choose, reject, or revise:

1. Is the Stage 0 toolbox and its scope boundary (Part A) an accurate reading of your lecture?
2. Which projects do you want — the recommended {P4, P1, P2, P3}, or a different set?
3. For the non-GitHub sources (P2, P3, P5): will you drop the files into the repo, or should
   these projects be written to run on your machine rather than in this session?

No data will be acquired or transformed beyond the verification already reported until
this gate is passed.
