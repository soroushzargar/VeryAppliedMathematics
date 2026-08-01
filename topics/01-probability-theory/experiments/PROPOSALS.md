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

## Part F — Behavioural and data-driven social science candidates (added on request)

Selected under the same constraint as Part C, with an additional filter: each must sit in
behavioural science or computational social science, and each must bring something to the
toolbox that P1 and P3 (already selected) do not.

### B1 — The replication crisis, measured

**Motivating question.** In 2015, 270 researchers re-ran 100 published psychology studies.
97 of the originals had reported a statistically significant result; 36 of the replications
did. Is a 37% replication rate what the published literature's own claimed statistical power
predicts — or is it evidence that the published p-values never meant what they said?

**Why it belongs in Lecture 1.** This is the only project of the whole set where the object
of study *is the lecture itself*. Every concept in §13–§17 — p-values, Type I and Type II
error, power, publication bias, the forking paths — is the subject matter rather than the
instrument. It also carries the single best real application of Bayes' theorem (§8) in the
course: the Ioannidis calculation. Given a prior share π of tested hypotheses that are
actually true, power 1−β and level α,

  P(true | significant) = (1−β)π / [ (1−β)π + α(1−π) ]

For plausible π and the *actual* power values in this dataset, this number is far below what
readers assume — and it is nothing more than the law of total probability from §8.2.

**Unit of analysis.** original study–replication pair (100 pairs).

**Data — VERIFIED 2026-07-31.**

| Field | Value |
|---|---|
| Source | Open Science Collaboration, *Estimating the reproducibility of psychological science*, Science 349(6251), 2015 |
| Access | `git clone https://github.com/CenterForOpenScience/rpp` (public, cloned successfully) |
| File | `data_allformats/RPPdataConverted.csv` — **168 rows × 138 columns** |
| Key columns (verified present) | `Reported.P.value.O`, `Calculated.P.value.O`, `P.value.R`, `Effect.size.O`, `Effect.Size.R`, `N.O`, `N.R`, `Actual.Power.O`, `Planned.Power`, `80.power`, `90.power`, `95.power`, `Replicate.R`, `Journal.O`, `Discipline.O` |
| Licence | CC0 / open |

**Genuine curation work.** The file is a hand-curated coding sheet, not a clean export: 168
rows for ~100 studies (multiple effects per study — deciding the unit of analysis is a real
judgment call and changes the answer); several p-value columns that disagree (reported vs.
recalculated — the disagreements are themselves a finding); effect sizes recorded in mixed
metrics needing harmonisation; missing values that are *informative* (studies not completed).

**Toolbox usage.** "Did it replicate" = Bernoulli (§5) → MLE p̂ and CLT/binomial CI (§9, §11);
compare the observed replication rate against the rate the originals' own **power** implies
(§14) — a direct, honest test of a Type II error claim; **p-curve**: the distribution of
original p-values under the null should be uniform, and under a real effect right-skewed, so
a pile-up just below 0.05 is diagnostic (§13, §17); **Bayes/PPV** as above (§8); bootstrap
CIs for the replication rate split by journal and discipline (§11.3); multiplicity when
comparing subgroups (§17).

**Inferential risks.** The 100 studies are not a random sample of psychology (sampling frame
was three journals, 2008); replication "success" has several competing definitions (p<0.05
in the replication, effect in the CI of the original, subjective judgment) and the headline
number moves with the definition — this is a forking path *inside the replication study
itself* and should be reported as such; replications themselves have finite power; multiple
effects per paper are not independent.

**Not a reproduction?** The headline 36/97 is famous, so we must not present it as discovery.
The non-derivative part is the **conditional** analysis: does replication success track the
original's power, its p-value's distance from 0.05, its sample size, its discipline? And the
PPV calculation for *this* literature with *its measured* power. Framed honestly, this is
re-analysis with a teaching purpose, not a novelty claim — that should be stated in the report.

**Feasibility:** access **High (verified)** · cleaning Medium · lecture fit **Very High** · interpretability High · social relevance High · failure risk Low.

---

### B2 — The megastudy and the winner's curse

**Motivating question.** 689,693 Walmart pharmacy customers were randomly assigned to one of
22 behavioural-science text-message nudges or a business-as-usual control, to raise flu
vaccination. 37 behavioural scientists designed the arms; ~430 forecasters predicted which
would win. Which nudges actually worked — and how much of the winner's apparent advantage is
real rather than the luck of being the best of 22 draws?

**Why it belongs.** It is the **only** candidate in the entire set with random assignment, so
it is the only one where §16 licenses causal language and where the A/B testing material is
literal rather than illustrative. It also delivers two lessons no other project can:

1. With n ≈ 690,000, almost everything is "statistically significant" — forcing the separation
   of significance from effect size that §13's ASA remark demands.
2. The **winner's curse**: the best-performing of 22 arms has an upward-biased effect estimate
   by construction. This is §17's multiplicity argument turned into a decision problem —
   the policy question "which nudge should Walmart deploy next year?" has a different answer
   than "which nudge won?".

The forecaster data adds a bonus tie-in to P1: were the experts calibrated about their own field?

**Unit of analysis.** experimental arm (23 arms, including control).

**Data — NOT VERIFIED (host blocked here).**

| Field | Value |
|---|---|
| Source | Milkman et al., *A 680,000-person megastudy of nudges to encourage vaccination in pharmacies*, PNAS 119(6), 2022 |
| Access | Open access at `pnas.org/doi/full/10.1073/pnas.2115126119`; also PMC `PMC8833156` |
| What is needed | Per-arm n and vaccination rate — roughly 23 rows, transcribable by hand from the results table / SI |
| Status | Existence and design (689,693 participants, 22 arms + control, ~2.0pp average lift) confirmed by search; **the table itself has not been inspected** |

**Genuine curation work.** Modest by design — this project trades data-wrangling effort for
inferential depth. The transcription must be done carefully and checked (an arithmetic
cross-check that arm sizes sum to the reported total is a required validation step). If the
individual-level data proves available, the curation load rises substantially.

**Toolbox usage.** Two-proportion z-test per arm vs. control (§16.1); recompute the design's
own **sample size and power** from §16.2 and compare against what was actually run (§14);
22 comparisons ⇒ **Bonferroni vs. BH** (§17), with the honest observation that at this n the
correction barely matters — which is itself the lesson that multiplicity bites hardest when
n is small; **winner's curse quantified by simulation**: draw 22 arms from the estimated
effect distribution, record the max, and measure the upward bias of the winner (§7 CLT +
§17); CI and bootstrap for the ranking's stability (§11).

**Inferential risks.** Multiple comparisons on the *ranking* rather than on any single arm;
the control is business-as-usual, not placebo; external validity (Walmart pharmacy customers,
flu, US, 2020); effects measured over a fixed window, so novelty effects (§16 remark) are
plausible; with aggregate data we cannot check randomisation balance ourselves.

**Feasibility:** access Medium (manual transcription, ~23 rows) · cleaning **Low** · lecture fit **Very High** · interpretability **Very High** · social relevance High · failure risk Low.

---

### B3 — The big-data paradox: 54,513 respondents, still the wrong answer

**Motivating question.** The YouGov–Imperial COVID Behaviour Tracker surveyed tens of
thousands of people per country, weekly, for years. Its German file alone holds 54,513
respondents. Does a sample that large give you the right answer — and what happens to the
confidence interval when it doesn't?

**Why it belongs.** It is the cleanest possible demonstration of the difference between
*variance* and *bias*, using real behavioural data. The panel is opt-in and online, i.e. a
**non-probability sample**. Take a quantity the panel measures that is also known officially
(e.g. self-reported vaccination status vs. the RKI's administrative vaccination figure) and
you get the picture the lecture needs: the confidence interval shrinks exactly as §2 and §7
promise, tightening around a number that is *wrong*, and the interval never notices. This is
Meng's "big data paradox", and it is the strongest available argument for why §2's LLN is a
statement about sampling error only.

It is a natural companion to P3: same conclusion (real error ≫ sampling error) reached through
a completely different mechanism (self-selection rather than polling method), on individual-level
behavioural data rather than aggregate poll numbers.

**Unit of analysis.** respondent (individual microdata), aggregated to country–week.

**Data — VERIFIED 2026-07-31.**

| Field | Value |
|---|---|
| Source | YouGov / Imperial College London COVID-19 Behaviour Tracker |
| Access | `git clone https://github.com/YouGov-Data/covid-19-tracker` (public, cloned successfully) |
| Contents | `data/<country>.csv` or `.zip` for ~30 countries; `codebook.xlsx`; `countries.csv`; full English questionnaire PDF |
| Germany file (inspected) | `data/germany.zip` → `germany.csv`, **54,513 rows × 511 columns**, weekly waves via `qweek`, `endtime` timestamps |
| Content (verified in codebook) | Self-reported symptoms, testing, isolation, mask use, hand-washing, contact counts, household composition, demographics; attitudinal items including *"It is likely that I will get coronavirus (COVID-19) in the future"* and *"how likely is it that you will lose your job over the next 6 months?"* |
| Comparison source | RKI vaccination/case data on GitHub (already verified accessible for P4) |

**Genuine curation work.** 511 columns with opaque names (`i5_health_3`) requiring the codebook
to decode; questions asked in different countries at different times (there is a dedicated
`Where and when questions were asked.xlsx` — coverage is genuinely ragged); harmonising `qweek`
to calendar weeks to join official statistics; deciding how to treat weights (the panel ships
weights — using them vs. not is an analytical fork worth reporting both ways); recoding Likert
scales; handling "prefer not to say".

**Toolbox usage.** LLN and the σ/√n rate (§2) applied to a growing sample; CLT-based CI for a
proportion (§7, §11) computed at n = 1,000 / 10,000 / 54,513 to show the interval collapsing;
the official figure as ground truth ⇒ **bias, and the fact that no amount of n removes it**;
bootstrap (§11.3); comparison across ~30 countries ⇒ multiplicity (§17); optional (§12) if
a numeric probability item can be constructed.

**Honest limitation to state up front.** The subjective-likelihood items are **ordinal Likert
scales, not numeric probabilities** (verified in the codebook). A strict calibration analysis
in the sense of §12 therefore is *not* available from the risk-perception items without an
arbitrary mapping from "quite likely" to a number. That mapping would be a researcher degree
of freedom and should not be quietly imposed. The bias-vs-variance analysis above does not
depend on it.

**Inferential risks.** Self-report bias — especially social desirability on mask-wearing and
isolation compliance, which biases in a *known direction* and is worth stating; the official
comparison figure has its own measurement problems (administrative undercounting); differential
non-response over time as pandemic interest waned; weights are constructed against census
margins and may partially close the gap, which is itself the finding to report.

**Feasibility:** access **High (verified)** · cleaning **High** (511 columns, ragged coverage) · lecture fit High · interpretability High · social relevance High · failure risk Low-Medium.

---

## Part I — P6: Unhappiness and the vote (requested topic)

Requested framing: *"if the economy starts to make people unhappy, they tend to vote more for
conservatives."* Two things have to be said before any design.

### I.1 The hypothesis as stated is probably the wrong one — and that is the opportunity

The economic-voting literature's central, repeatedly replicated finding is **anti-incumbent,
not pro-conservative**. When conditions worsen, voters punish whoever is in office, left or
right (Kramer 1971; Fiorina; Lewis-Beck & Stegmaier). Two refinements matter here:

- **Funke, Schularick & Trebesch (2016)**, *Going to extremes: politics after financial crises,
  1870–2014*, European Economic Review 88: across 20 advanced economies and 800+ elections,
  far-right vote share rises about **30% after a financial crisis** — and notably *not* after
  ordinary recessions or non-financial macro shocks. So there is a right-ward result, but it is
  specific to financial crises, not to bad economies generally.
- **Ward (2020)**, *Happiness and Voting: Evidence from Four Decades of Elections in Europe*,
  AJPS 64: national subjective well-being predicts **governing-party** vote share, and explains
  more variance than standard macroeconomic indicators. Uses Eurobarometer life satisfaction
  across 15 European countries. Replication data is public on Harvard Dataverse.

So the requested hypothesis conflates two distinct claims:

> **H_incumbent:** unhappiness → the *governing* parties lose votes.
> **H_right:** unhappiness → *right-wing* parties gain votes.

These make different predictions whenever the incumbent is itself right-wing, and **the data can
separate them**. That is what turns a stated belief into a real study: the project is not "show
that unhappiness helps conservatives", it is "find out which of two rival accounts the data
supports" — with a live possibility that the requested hypothesis loses.

### I.2 The toolbox problem, stated honestly

This is natively a regression question — panel data, country fixed effects, controls. Lecture 1
has **no regression, no correlation as inference, and no causal identification**. Rather than
smuggle in a method, the question gets reformulated into the shape the toolbox actually handles:
**binary outcomes and conditional probabilities**. That reformulation loses real power (see I.5)
and the report must say so plainly. What survives is genuinely defensible.

### I.3 Data — VERIFIED 2026-07-31 (both sources downloaded and inspected)

| Field | Value |
|---|---|
| Political data | **ParlGov** (Döring & Manow), mirrored at `github.com/hdigital/parlgov` — cloned successfully |
| `view_election.csv` | 8,997 party-election rows; 844 distinct parliamentary elections; columns `country_name, election_date, party_name, vote_share, seats, left_right, election_type` |
| `view_cabinet.csv` | 12,640 rows; `cabinet_party`, `prime_minister`, `start_date` — **this is what identifies the incumbent** |
| `view_party.csv` | 1,707 parties with `family_name` and `left_right`. Family counts: Liberal 274, **Conservative 264**, Social democracy 201, **Right-wing 189**, Communist/Socialist 163, Christian democracy 120, Green 87, Agrarian 59 — conservative and far-right are separately identifiable |
| Well-being data | **Eurobarometer** "share of people who are happy", via `github.com/owid/owid-datasets` — cloned successfully |
| Coverage (verified) | **809 country-year observations, 37 countries, 1973–2016** — the same source Ward (2020) uses |

**Verified linkage feasibility** (I computed this, not estimated it):

| Step | Count |
|---|---|
| Parliamentary elections in ParlGov | 844 |
| …in Eurobarometer countries, 1974–2016 | 321 across 31 countries |
| …with happiness observed at t−1 **and** t−3 | 175 |
| …**and** with an identifiable governing cabinet | **175** |

So the analysis sample is **n = 175 elections across 31 countries**. Greece (17), Portugal (15),
Denmark (15) and Spain (13) contribute most; Croatia (6) and Estonia (7) least.

### I.4 Design

For each election, construct three binary variables:

- **Exposure:** did the happiness share *fall* between t−3 and t−1?
- **Outcome A (H_incumbent):** did the combined vote share of the outgoing cabinet parties fall
  relative to the previous election?
- **Outcome B (H_right):** did the combined vote share of right-of-centre parties rise?
  (Two definitions to be reported side by side: family ∈ {Conservative, Right-wing}, and
  `left_right` above a threshold.)

Then the analysis is a sequence of 2×2 tables:

1. P(incumbent loses | happiness fell) vs. P(incumbent loses | happiness rose) — §3 conditional
   probability, §16 two-proportion z-test, bootstrap CI on the difference (§11).
2. P(right gains | happiness fell) vs. P(right gains | happiness rose) — same machinery.
3. **The decisive cross-tab.** Split step 2 by whether the incumbent was *itself* right-wing.
   If "right gains under unhappiness" holds only when the incumbent is left, then H_right is
   H_incumbent wearing a costume. This is the intellectual heart of the project, and it is pure
   conditional probability — **no regression required**.
4. §8 Bayes, the diagnosticity inversion: P(happiness fell | incumbent lost). How much does an
   election result actually tell you about how the country was feeling?
5. §17: the design has many forks — the window (t−1 vs t−2 vs t−3), the "fell" threshold, the
   right-wing definition, votes vs. seats, whether to include the far right in "right". Report the
   **whole grid**, not the best cell. This is where the p-hacking material becomes self-applied.

### I.5 Power — computed before running anything, as §14 demands

Using the lecture's own formula (§16.2) inverted for the detectable difference:

| Split | n per group | Minimum detectable difference (α=0.05, power 0.80) |
|---|---|---|
| 175 elections, ~50/50 | 87 | **≈ 21 percentage points** |
| 2:1 split | 60 | ≈ 25 pp |
| Cross-tab by incumbent ideology (step 3) | 43 | ≈ 30 pp |

**This is the single most important number in the proposal.** The study can only detect very
large differences in probability. Anything subtle — and economic voting effects generally *are*
subtle — is invisible here. Two consequences, both of which must be stated in the report before
results are seen:

- A null result will be **uninformative about small effects**, and must not be reported as
  "no relationship exists".
- Because power is low, any "significant" finding that does appear is disproportionately likely
  to be noise or the product of the forking grid (§14 + §17 acting together). This is the
  winner's-curse logic from B2 in a different costume.

Effective n is lower still: 175 elections across 31 countries are **clustered**, so the bootstrap
must resample **countries**, not elections.

### I.6 Inferential risks

Clustering by country and serial dependence within a country's election sequence; **ecological
inference** — country-level association says nothing about which individuals switched votes;
reverse causality (election campaigns and outcomes affect reported happiness); Eurobarometer's
happiness measure is a survey estimate with its own sampling error, which the analysis treats as
if it were known exactly; the happiness series has gaps and changes question wording over four
decades; "incumbent" is ambiguous for coalition governments and for caretaker cabinets (ParlGov
flags `caretaker`, which must be handled explicitly); party family coding changes as parties
rename and split.

### I.7 Relation to the anchor studies

This is deliberately a **cruder re-examination of Ward (2020)** using the same two data sources,
with regression replaced by conditional probabilities. That framing should be explicit in the
report: we are not claiming to improve on it. The value is (a) that the incumbent-vs-right
comparison is made head-to-head and transparently, and (b) that the power calculation is done
*first* rather than after the fact. If the finding matches Ward's, that is a reassuring
sanity check on a simple method; if it does not, the most likely explanation is our low power,
not a refutation.

**Feasibility:** access **High (both sources verified)** · cleaning Medium-High · lecture fit **High** · interpretability High · social relevance High · failure risk **Medium** (underpowered by construction).

---

## Part H — Object of study: what each project actually examines

A project's *topic* and its *object of study* are not the same thing, and for the candidates
here the difference decides which questions are answerable.

| Project | The row in the dataset is… | The object of study is… | Population the conclusion applies to |
|---|---|---|---|
| P1 Forecasts | a quantile of one team's forecast | **a probabilistic claim** made by a model | ILI/ARI forecasts submitted to RespiCast, 2024–2026 |
| P3 Polls | one institute's final poll | **a probabilistic claim** made by a pollster | German federal polls, ~2005–2025 |
| B1 Replication | one published effect + its re-run | **a published evidential claim** — not the psychological effect | significant findings in 3 psych journals, 2008 |
| B2 Megastudy | one experimental arm | **an intervention** | Walmart pharmacy customers, US, autumn 2020 |
| B3 Panel | one respondent | **a measurement instrument** (the survey estimate) | people who self-select into an online panel |

**Consequence.** P1, P3 and B3 all study *someone's numerical claim versus reality*. They
differ in mechanism (model forecast / poll / self-selected panel) but are the same kind of
investigation. B1 also audits claims, but the questions it unlocks — power, and the posterior
probability that a significant finding is true — are covered by nothing else in the set.
**B2 is the only project that studies an intervention rather than a claim**, and therefore the
only one that can answer "does doing X change behaviour?".

### What each behavioural candidate can and cannot answer

**B1 — object: a published evidential claim.** Note the reframe: the psychological effects
themselves (anchoring, priming) are *not* under study. Researcher and publication-system
behaviour is.

*Answerable:* (1) what fraction of significant originals replicated, with a CI; (2) whether
replication success depends on the original's p-value — does p ∈ [0.04, 0.05] fare worse than
p < 0.001 (§3 conditional probability); (3) whether the observed replication rate is consistent
with the power the originals themselves imply (§14) — if observed ≪ predicted, then either the
true effects are smaller than published or the published estimates are selection-inflated;
(4) whether the p-value distribution looks like a literature of real effects or shows a pile-up
below 0.05 (§13, §17); (5) the Bayes inversion — **what prior share π of true hypotheses would
be needed to explain a 37% replication rate?** (§8); (6) effect-size shrinkage, original vs
replication.

*Not answerable:* whether any particular effect is real; whether psychology replicates worse
than other fields (no comparison frame in this data); what *causes* a study to replicate —
that is observational and would need regression, which is outside the toolbox.

**B2 — object: an intervention.** The 690,000 people are the measurement instrument; the 23
arms are the units of the multiplicity analysis.

*Answerable:* (1) the causal effect of each nudge versus business-as-usual — **licensed by
randomisation, §16, and by nothing else in this set**; (2) a design audit — what effect size
was this study actually powered to detect (§16.2, §14), which reframes what "significant" means
at this n; (3) how the set of winners changes under Bonferroni vs BH (§17); (4) the
**winner's curse** — if you deploy the top-ranked arm next season, what lift should you honestly
expect, given that it won a 22-way contest? That is a decision-relevant estimand, not just a
methodological remark; (5) if the forecaster data is reachable, whether ~430 experts were
calibrated about their own field.

*Not answerable:* why a nudge worked (no mechanism); generalisation beyond US pharmacy flu
shots in 2020; whether effects persist once the novelty fades (§16 remark).

**B3 — object: a measurement instrument.** The behaviour is the topic; the *gap between the
panel's estimate and the truth* is the object.

*Answerable:* (1) how large the bias is against an officially known quantity; (2) **at what n
does bias overtake sampling error** — computing the CI at n = 1,000 / 10,000 / 54,513 and
watching it shrink around the wrong number (§2, §7, §11). The crossover n is typically in the
low hundreds, which is the number that makes the lecture's point; (3) whether the shipped
survey weights close the gap (report both ways — it is an analytical fork); (4) whether bias
varies across ~30 countries and waves (§17).

*Not answerable:* individual-level behaviour causally; anything direct about non-respondents;
and **not** strict §12 calibration of risk perception, because those items are ordinal Likert
rather than numeric probabilities (verified in the codebook).

---

## Part G — Revised decision matrix

Selected so far: **P3** (polling accuracy) and **P1** (forecast calibration).

| Lecture concept | P1 ✔ | P3 ✔ | B1 Replication | B2 Megastudy | B3 Big-data paradox |
|---|:--:|:--:|:--:|:--:|:--:|
| LLN / frequentist meaning | ● | ● | | | ●● |
| Distribution catalog | ● | | ● | ● | |
| Concentration inequalities | | | | | |
| CLT + normal approximation | ● | ●● | ● | ●● | ●● |
| **Bayes / MAP / priors** | | ● | **●●** | | |
| MLE | ●● | ●● | ● | | ● |
| Confidence intervals | ●● | ●● | ● | ● | ●● |
| Bootstrap | ● | ● | ● | ● | ● |
| Calibration | ●● | ● | | ● | |
| Hypothesis testing / p-values | ● | ● | ●● | ●● | |
| **Type I/II error, power** | ● | | **●●** | ● | |
| e-values | ● | | | | |
| **A/B testing, randomisation, sample size** | ● | | | **●●** | |
| Multiplicity / p-hacking | ● | ● | ●● | ●● | ● |
| **Sampling bias** (named in `plan.md`) | | ● | | | **●●** |
| Data verified accessible | **yes** | no | **yes** | no (23 rows to transcribe) | **yes** |
| Randomisation ⇒ causal claims licensed | no | no | no | **yes** | no |

**Recommendation for the remaining one or two slots: B1, then B2.**

- **B1** fills the two largest holes left by P1+P3: Bayes/priors and power/Type II error, and it
  does so on data I have already downloaded and inspected.
- **B2** is the only way to cover randomisation and A/B testing on real data, and it is the
  cheapest project of all five to acquire (~23 numbers) while being one of the richest to analyse.
- **B3** is excellent but overlaps P3's core message. Take it *instead of* P3 if the scraping
  burden of P3 turns out to be prohibitive — it reaches a similar conclusion with verified,
  already-accessible data and no scraping at all. That is a genuine fallback worth keeping.

With {P3, P1, B1, B2}, the only uncovered row is **concentration inequalities** (Chebyshev /
Hoeffding, §6). P4 was the project that carried those. If §6 must appear, either swap B2 for P4
or add a short §6 sub-analysis inside P1 (a Hoeffding bound on how far a team's empirical
coverage can stray from nominal at a given number of forecasts) — the latter is cheap and
honest, and I would do that by default.

---

## Part E — Approval gate

**Decisions recorded so far (2026-07-31):**

| Decision | Alternatives considered | Rationale | Status |
|---|---|---|---|
| Select **P3** (polling accuracy) | P2, P4, P5 | Answers the lecture's own opening question; best toolbox fit of Part C | Approved by Soroush |
| Select **P1** (forecast calibration) | — | Verified data; deepest calibration audit available | Approved by Soroush |
| Non-reachable sources → **scripts written to run locally** | Commit raw files to repo; defer to verified projects only | Keeps the repo free of third-party raw data; accepts that I cannot validate against real files | Approved by Soroush |
| Add behavioural / data-driven social science candidates before proceeding | Proceed directly to Stage 2 on P1+P3 | Requested by Soroush | Done → Part F |
| **P3 scoped to federal elections only** | Federal + 16 state elections; swap P3 for B3 | Avoids party-harmonisation across 16 Länder; accepts a smaller panel and therefore a wider CI on the error-inflation factor | Approved by Soroush |
| **§6 concentration inequalities folded into P1** | Bring P4 back; leave §6 uncovered | Keeps the project count down; a Hoeffding bound on coverage deviation is honest and cheap | Approved by Soroush |
| Object-of-study clarification requested before selecting among B1/B2/B3 | — | Requested by Soroush | Done → Part H |
| Topic pivot to economy → voting (**P6**) | B1 / B2 / B3 as proposed | Requested by Soroush: *"if economy starts to make people unhappy, they tend to vote more for conservatives"* | Proposed → Part I; B1/B2/B3 selection deferred |
| P6 reframed as two rival hypotheses (incumbent vs. right) | Test the requested hypothesis as stated | The literature finds anti-incumbent effects, not pro-conservative ones; testing both head-to-head makes the requested belief falsifiable rather than assumed | **Awaiting approval** |

**Open gate — please choose, reject, or revise:**

1. Is the Stage 0 toolbox and its scope boundary (Part A) an accurate reading of your lecture?
2. **P6 (Part I): approve the two-rival-hypotheses reframing?** The requested hypothesis becomes
   one of two competing accounts rather than the thing to be demonstrated.
3. P6 is underpowered by construction (≈21pp minimum detectable difference at n=175). Accept that
   and proceed with the null-result caveat built in, or narrow the scope to raise power?
4. Does P6 replace one of the earlier projects, or join them? Current selections: P1, P3.
5. Which of **B1 / B2 / B3**, if any, still join? (Earlier recommendation: B1, then B2.)

No data will be acquired or transformed beyond the verification already reported until
this gate is passed.
