# Decision Log — P6

Every analytical choice that could have gone otherwise, with what was rejected and
what it implies. Kept so that a reader can audit the researcher degrees of freedom
rather than having to guess at them.

| # | Decision | Alternatives considered | Rationale | Implication |
|---|---|---|---|---|
| 1 | Reframe the requested hypothesis as **two rival hypotheses** | Test "unhappiness helps conservatives" as stated | The economic-voting literature predicts anti-incumbent effects; testing only the stated version would assume the answer | Makes the requested belief falsifiable. It was in fact falsified |
| 2 | Unit = election, with the previous election as the baseline | Country-year panel; party-election rows | The comparison "did they lose ground" needs a previous election; matches how results are reported publicly | Countries with more elections contribute more rows — handled by clustering the bootstrap |
| 3 | Exposure = happiness at t−1 vs t−3 | t vs t−1; t−1 vs t−2; t−1 vs t−4 | Election-year readings are contaminated by the campaign; ~3 years spans a government's working life | Alternatives are all run in the forking grid (§5 of the report) |
| 4 | Incumbent = `cabinet_party = 1` in the latest cabinet starting before the election | PM's party only; largest governing party | Coalitions govern jointly; punishing "the government" means all of it | Junior partners weighted identically to the PM's party — a real simplification |
| 5 | Right = ParlGov families {Conservative, Right-wing} | `left_right ≥ 6.5`; far right alone | The stated hypothesis says "conservatives", which covers mainstream and radical right | Both definitions reported; neither shows an effect |
| 6 | Primary outcomes are **binary** | Continuous change in vote share | The lecture's deepest tools are for proportions; binary keeps the analysis inside the toolbox | Cost most of the power — see decision 10 |
| 7 | Bootstrap resamples **countries** | Resample elections | Elections within a country share an electorate, party system and government sequence | Wider, honest intervals; resampling elections would have understated uncertainty |
| 8 | Power computed **before** interpreting results | Report power only if the result is null | Post-hoc power is a known fallacy and invites motivated reasoning | Fixes in advance what a null is allowed to mean |
| 9 | Report the **whole** forking grid | Report the pre-specified test only | The multiplicity lesson is part of the point, and hiding the grid is what §17 warns about | 2 hits vs 2.7 expected; none survive correction |
| 10 | Add continuous outcomes as **secondary, exploratory** | Promote it to primary since it "works"; omit it | It is theoretically motivated (Ward 2020 uses continuous vote share) but was chosen after the primary test came back null | Reported as the strongest defensible version, explicitly not as confirmation |
| 11 | Keep elections where a governing party dissolved | Drop them silently | A mechanical fall to zero is not the same as being voted out, but dropping cases quietly hides a choice | Flagged as `inc_clean` and run as a robustness fork; conclusions unchanged |
| 12 | Treat Eurobarometer happiness as measured exactly | Propagate its sampling error | The published series carries no per-country-year standard errors | Understates total uncertainty; stated in the report's limitations |
| 13 | Raw data not committed to the repo | Commit raw CSVs for offline reproducibility | Keeps third-party data out of the course repo; `00_acquire.py` refetches and pins commits | Reproduction needs network access to GitHub |

## Open items

- No financial-crisis indicator, so Funke, Schularick & Trebesch (2016) is **not**
  tested. Adding a crisis chronology is the single highest-value extension.
- The right-incumbent stratum has n = 48 and a minimum detectable difference near
  30 pp. It is close to uninformative alone and should not be read as a null.
