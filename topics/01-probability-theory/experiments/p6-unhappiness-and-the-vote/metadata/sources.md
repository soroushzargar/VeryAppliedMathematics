# Data Sources

Verified by download and inspection on 2026-07-31. Exact commits in `provenance.json`.

## 1. ParlGov — parties, elections, cabinets

| | |
|---|---|
| Publisher | Döring & Manow, ParlGov project (parlgov.org) |
| Access used | GitHub mirror `https://github.com/hdigital/parlgov` |
| Why the mirror | parlgov.org is unreachable from the analysis container; the mirror carries the same CSV export |
| Subtree used | `public/data/parlgov-development_csv-utf-8` |
| Unit | party × election, party × cabinet |
| Coverage | European and OECD democracies; 844 national parliamentary elections |
| Files used | `view_election.csv` (8,997 rows), `view_cabinet.csv` (12,640 rows), `view_party.csv` (1,707 rows) |
| Known issues | Party vote shares do not always sum to 100 (minor parties omitted); party families are analyst-coded; `left_right` is time-invariant per party |

## 2. Eurobarometer life satisfaction — via Our World in Data

| | |
|---|---|
| Original publisher | European Commission, Eurobarometer |
| Access used | GitHub `https://github.com/owid/owid-datasets` |
| Dataset | `datasets/Life satisfaction – Eurobarometer (2017)` |
| Variable | Share of people who report being happy (%) |
| Unit | country × year |
| Coverage | 809 observations, 37 countries, 1973–2016 |
| Known issues | Survey estimate treated here as measured exactly; wording and country coverage change over four decades; the "European Union" aggregate row is dropped |

## 3. Not used, but relevant

- Ward (2020) replication data, Harvard Dataverse doi:10.7910/DVN/QWLGGN — the study
  closest to this design. Not reachable from the container.
- A financial-crisis chronology (e.g. Jordà–Schularick–Taylor) would be required to
  test Funke, Schularick & Trebesch (2016). Not currently available here.
