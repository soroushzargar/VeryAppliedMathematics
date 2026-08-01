# The Studies

Documentation of the published work this project sits on top of. Nothing here is
our own finding; this is the map of what is already known, written so that a
student who has seen Lecture 1 can read it.

---

## 1. The core claim of economic voting: punish the incumbent

The oldest and most repeatedly confirmed finding in this literature is not about
ideology at all. It is about **office**.

**Kramer (1971)**, *Short-Term Fluctuations in U.S. Voting Behavior, 1896–1964*,
American Political Science Review 65(1). Established the modern form of the
question: congressional vote swings track economic conditions in the year before
the election. The mechanism proposed is retrospective — voters reward or punish
performance rather than forecasting policy.

**Fiorina (1981)**, *Retrospective Voting in American National Elections*, Yale
University Press. Formalised retrospective voting: the voter is not a policy
analyst but an auditor. This is what makes the prediction directional in
*office*, not in *ideology* — a bad economy is bad news for whoever is in charge.

**Lewis-Beck & Stegmaier (2000)**, *Economic Determinants of Electoral Outcomes*,
Annual Review of Political Science 3. The standard survey. Their summary across
hundreds of studies: economic conditions matter, the effect is on incumbent
support, and effect sizes are modest and vary substantially with institutional
context (coalition governments dilute responsibility; clarity of responsibility
strengthens the effect).

**Why this matters for us.** The stated hypothesis — unhappiness helps
conservatives — is *not* this literature's prediction. The literature predicts
unhappiness hurts governments. When the government is left-wing those two
predictions coincide, which is very likely why the belief feels well supported.

---

## 2. The exception: financial crises really do go right

**Funke, Schularick & Trebesch (2016)**, *Going to extremes: Politics after
financial crises, 1870–2014*, European Economic Review 88: 227–260.

- **Data.** A purpose-built long-run dataset: 20 advanced economies, more than
  800 general elections, 1870–2014, combined with a standard chronology of
  financial crises.
- **Finding.** After a **financial** crisis, far-right vote share rises by about
  **30%** on average. Government majorities shrink, polarisation rises, and
  policy uncertainty increases. Effects persist for roughly a decade.
- **The crucial negative result.** They do **not** find the same pattern after
  ordinary recessions, or after severe non-financial macroeconomic shocks. The
  right-ward movement is specific to financial crises.
- **Interpretation offered.** Financial crises invite a blame narrative —
  attributing the loss to elites, minorities or foreigners — that the radical
  right is positioned to supply.

**Why this matters for us.** This is the strongest published support for
something like the requested hypothesis, and it is *conditional*: it is about
crises, not about bad economies generally, and about the far right specifically
rather than conservatives broadly. Our data covers 1976–2016 and does not
identify financial crises, so we are **not** testing this claim. Worth stating
plainly, because a null result from us is not evidence against Funke et al.

---

## 3. The study we are closest to: wellbeing beats GDP

**Ward (2020)**, *Happiness and Voting: Evidence from Four Decades of Elections
in Europe*, American Journal of Political Science 64(3): 504–518.

- **Data.** Eurobarometer subjective wellbeing, aggregated to the national level,
  matched to general elections across 15 European countries over four decades —
  **the same two ingredients this project uses.**
- **Finding.** National subjective wellbeing predicts **governing-party** vote
  share, and explains more of the variance than standard macroeconomic
  indicators (GDP growth, unemployment, inflation) do.
- **Method.** Panel regression with country and year fixed effects — outside the
  Lecture 1 toolbox.
- **Replication data.** Public, Harvard Dataverse, doi:10.7910/DVN/QWLGGN.

**Why this matters for us.** Ward's outcome variable is the *governing party's*
vote share. Once again the dependent variable is office, not ideology. Our
project is deliberately a cruder version of this: same data sources, regression
replaced by conditional probabilities and two-sample tests. We should therefore
expect to recover a weaker version of his result if our method has any power at
all — and that expectation is itself a check on the method.

---

## 4. The adjacent literature on economic shocks and the radical right

Included for completeness, and because it is what people usually have in mind
when they state the hypothesis. All of it uses instrumental variables or
difference-in-differences, i.e. **outside our toolbox**, and none of it is being
tested here.

- **Colantone & Stanig (2018)**, *The Trade Origins of Economic Nationalism*,
  American Journal of Political Science 62(4). Regions of Western Europe more
  exposed to Chinese import competition show higher radical-right support.
- **Autor, Dorn, Hanson & Majlesi (2020)**, *Importing Political Polarization?*,
  American Economic Review 110(10). Trade-exposed US commuting zones elected
  more ideologically extreme representatives.
- **Dippel, Gold & Heblich**, on German regions: import competition raises
  far-right vote share, with labour-market adjustment as the channel.

The common structure: a *localised, attributable* economic shock moves votes
toward the radical right. That is a much more specific claim than "a bad economy
makes people vote conservative", and the specificity is doing real work.

---

## 5. What the literature does not settle

- Whether **subjective** unhappiness adds anything beyond objective economic
  conditions. Ward says yes; this is not universally accepted.
- Whether the right-ward movement after crises is about **ideology** or about
  **anti-incumbency plus who happened to be governing** during the crisis decade.
- How much of the cross-national evidence is driven by a handful of
  high-salience cases (Weimar Germany, post-2008 Southern Europe).

The second of these is exactly the question our design is built to probe, and it
is the reason the analysis is structured as two rival hypotheses rather than one.

---

## References

1. Kramer, G. H. (1971). Short-Term Fluctuations in U.S. Voting Behavior,
   1896–1964. *American Political Science Review*, 65(1), 131–143.
2. Fiorina, M. P. (1981). *Retrospective Voting in American National Elections*.
   Yale University Press.
3. Lewis-Beck, M. S., & Stegmaier, M. (2000). Economic Determinants of Electoral
   Outcomes. *Annual Review of Political Science*, 3, 183–219.
4. Funke, M., Schularick, M., & Trebesch, C. (2016). Going to extremes: Politics
   after financial crises, 1870–2014. *European Economic Review*, 88, 227–260.
5. Ward, G. (2020). Happiness and Voting: Evidence from Four Decades of Elections
   in Europe. *American Journal of Political Science*, 64(3), 504–518.
6. Colantone, I., & Stanig, P. (2018). The Trade Origins of Economic Nationalism.
   *American Journal of Political Science*, 62(4), 936–953.
7. Autor, D., Dorn, D., Hanson, G., & Majlesi, K. (2020). Importing Political
   Polarization? *American Economic Review*, 110(10), 3139–3183.
