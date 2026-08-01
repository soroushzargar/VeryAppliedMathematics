# Net migration × governing party

Working notes for a statistical analysis linking US county net-migration estimates
to the partisan control of the area at the time of measurement and five years prior.

## 1. The migration data

**Source:** [netmigration.wisc.edu](https://netmigration.wisc.edu/) — *Age-Specific Net
Migration Estimates for US Counties, 1950–2020*, Applied Population Laboratory,
UW–Madison (Egan-Robertson, Curtis, Winkler, Johnson, Bourbeau, 2024). Also
deposited at ICPSR ([study 39582](https://www.icpsr.umich.edu/web/ICPSR/studies/39582)
for 2010–2020; [34638](https://www.icpsr.umich.edu/web/HMCA/studies/34638) for 2000–2010).

**Structure.** The unit of observation is a county × decade × demographic cell:

| dimension | levels |
| --- | --- |
| geography | all US counties (~3,100), also aggregated to state |
| period | 7 decades: 1950–60, 60–70, 70–80, 80–90, 90–2000, 2000–10, 2010–20 |
| age | five-year cohorts, indexed by age *at the start* of the decade |
| sex | male, female |
| race / Hispanic origin | White / Black / other, Hispanic origin (coding varies by decade) |

Each cell carries a **net migration count** and a **net migration rate** (migrants
divided by the expected population — so the denominator is the at-risk population,
not the end-of-decade count).

**How the numbers are made — this matters for the modelling.** These are not
observed migration flows. They are *forward cohort residuals*: take the census
count at the start of the decade, adjust for census under/overcount, age it forward
ten years using county-specific births and deaths by age/sex/race/Hispanic origin,
and subtract the resulting "expected population" from the actual census count at the
end of the decade. The residual is attributed to net migration.

Three consequences worth carrying into any regression:

1. **It is net, not gross.** A county with 10,000 in and 10,000 out looks identical
   to one with no movement at all. Political effects on in- and out-migration can
   cancel.
2. **It is decadal, not annual.** The finest temporal resolution is a ten-year
   window. "Party at the time of collection" and "party five years before" therefore
   land *inside* one measurement interval, not at two separate observations.
3. **The residual absorbs every error in the components.** Census coverage error,
   vital-statistics misallocation, and — for 2010–2020 — the Census Bureau's
   differential-privacy noise injection all flow into the migration estimate. There
   is a published assessment of exactly this
   ([Population Research and Policy Review, 2021](https://link.springer.com/article/10.1007/s11113-021-09664-5));
   the noise is largest in small counties and small demographic cells, which argues
   for population-weighting and for treating small-cell rates with suspicion.

### Getting the migration data

**This session cannot download it.** `netmigration.wisc.edu` is blocked by the
environment's egress policy — the proxy returns 403 on CONNECT, for both `curl` and
`WebFetch`. Same for ICPSR, census.gov, and every other non-GitHub host. Only GitHub
and the package registries are reachable here.

The file must be fetched from a browser and placed in `data/netmigration/`:

- Full 2010–2020 extract: `https://netmigration.wisc.edu/documents/NME_1020_data_beta.zip`
  (this direct URL is confirmed in use by the [`antonbabkin/rurec`](https://github.com/antonbabkin/rurec)
  package, `R/dataprep_prosperity.R`).
- All decades, with a county/decade/characteristic picker: the **Data Download** tab
  at [netmigration.wisc.edu](https://netmigration.wisc.edu/), or the ICPSR deposits.

Then:

```bash
python3 src/inspect_netmigration.py data/netmigration/NME_1020_data_beta.zip
```

which unpacks the archive, profiles every table in it, and writes a full data
dictionary to `out/netmigration_dictionary.md` — column names, value sets for the
age/sex/race codings, and row counts. That is the point at which the exact column
mapping gets pinned down.

## 2. The governing-party data (primary measure)

**Decision:** "the party governing that part" resolves to **state government partisan
control** — governorship plus legislative control. It is the only measure that is
genuinely *governing* rather than merely preference, and the only one available
across all seven migration decades.

**Source:** Klarner, *Partisan Balance for State Government*, 1934–2011. The
canonical hosts are unreachable from this session; the file was recovered from the
replication archive of [`carlislerainey/asking-acting`](https://github.com/carlislerainey/asking-acting)
and is committed at `data/state/klarner-partisan-balance.csv`.

`src/build_state_party_panel.py` derives the measures and writes two tables:

- `out/state_party_panel.csv` — state × year, 4,100 rows, 50 states, 1934–2015
- `out/state_party_by_decade.csv` — state × decade, predictor rows only

Derived measures: `gov_party` (DEM/REP/OTHER), `leg_cont`, `split_leg`, chamber
Democratic shares, `unified_dem` / `unified_rep` (governor *and* both chambers), and
`dem_control_index`, a continuous [0,1] index for when a three-level categorical is
too coarse.

**Validation.** The party coding is asserted in-script against six governorships
whose party is not in dispute (Reagan CA 1970, Brown CA 1978, Rockefeller NY 1970,
Clements TX 1990, Dixon AL 1939, Granholm MI 2005) — all pass. Pre-statehood rows
for Alaska and Hawaii are correctly empty (first party data 1959 and 1960). Governor
counts track history: 32 Republican governors in 1970 (the GOP peak), 30 in 2000.

**Coverage.** Complete for all 50 states 1934–2011; 2012–2015 rows exist but are
empty. This does not bite, because the predictor years are decade starts:

| decade | predictor year | Dem govs | Rep govs | missing |
| --- | --- | --- | --- | --- |
| 1950–60 | 1950 | 29 | 19 | 2 (AK, HI pre-statehood) |
| 1960–70 | 1960 | 33 | 17 | 0 |
| 1970–80 | 1970 | 18 | 32 | 0 |
| 1980–90 | 1980 | 31 | 19 | 0 |
| 1990–2000 | 1990 | 29 | 21 | 0 |
| 2000–10 | 2000 | 18 | 30 | 0 |
| 2010–20 | 2010 | 27 | 23 | 0 |

Nebraska is missing `leg_cont` in every year — its unicameral legislature is
nonpartisan, so this is correct behaviour, not a gap.

### Timing design

Net migration is measured over a ten-year window, so "five years before collection"
is operationalised against the **decade midpoint**: the predictor is partisan control
five years prior to the midpoint, which is exactly the decade's **start year**.
Migration over 1950–60 is predicted by control in 1950, and so on. This gives the
intended causal ordering — politics first, then people move — without pretending the
migration data has annual resolution.

## 3. County partisan lean (secondary / control)

Acquired and validated (`data/elections/`, from
[tonmcg/US_County_Level_Election_Results_08-24](https://github.com/tonmcg/US_County_Level_Election_Results_08-24)):

county-level presidential returns for **2008, 2012, 2016, 2020, 2024**.

`src/build_party_panel.py` harmonises the four differently-shaped source files into
one long panel (`out/party_panel_county.csv`), keyed on `(fips, year)`, with
two-party Democratic share and margin. Coverage:

| year | counties |
| --- | --- |
| 2008 | 3,112 |
| 2012 | 3,112 |
| 2016 | 3,141 |
| 2020 | 3,152 |
| 2024 | 3,160 |

No duplicate `(fips, year)` rows; all FIPS map to a state.

### Two caveats on this source

**2016 does not reconcile with certified national totals.** Vote-weighted two-party
Democratic share comes out at 50.1%, against an actual 51.1%. The gap is almost
entirely California: the file reports 7.36M Clinton votes there against a certified
8.75M, i.e. the scrape predates California's late mail-ballot count. The Republican
national total is simultaneously ~1.9M too high. 2008, 2012, 2020 and 2024 all
reconcile to within a rounding error. **2016 should not be used as-is.** The clean
substitute is the MIT Election Data and Science Lab `countypres_2000-2020` file on
Harvard Dataverse — which is also blocked here and would need manual download.

**County counts exceed the ~3,143 real counties across years (3,235 distinct FIPS
in the pooled panel).** Alaska reports by house district and DC by ward, and those
geographies are renumbered between cycles. Alaska and DC need special handling or
exclusion before any county-level merge.

### Role in the design

County presidential returns only reach 2008, covering the last migration decade and
a half — so they cannot serve as the main predictor. They enter as a **control and
robustness check** on the 2010–20 decade: state partisan control is uniform within a
state, and county lean is what distinguishes a Democratic county in a
Republican-governed state from a Republican one. Extending county lean back to 1950
would need historical returns (ICPSR 8611 / Dave Leip's atlas), also unreachable here.

## 4. Known modelling issues to settle

1. **State-level treatment, county-level outcome.** Partisan control varies across
   ~50 clusters while the outcome has ~3,100 units. Standard errors must be clustered
   on state, and the effective sample size for the party effect is the number of
   states, not counties.
2. **Selection runs both ways.** People move toward states whose politics they like,
   *and* migration changes who governs. A lagged predictor helps with ordering but
   does not by itself identify a causal effect — the state's prior migration trend
   predicts both.
3. **Confounding by region and climate.** Sun Belt states were both Republican-
   trending and warm during the decades of largest in-migration. Without region
   fixed effects or climate controls, the party coefficient will absorb the weather.
4. **Weighting.** Cohort-residual noise scales inversely with county size, so
   population-weighted estimates are the sensible default, with unweighted results
   reported alongside.

## Layout

```
data/state/         Klarner partisan balance 1934-2011 (committed)
data/elections/     county presidential returns 2008-2024 (committed)
data/netmigration/  empty - drop the APL file here (blocked from this session)
src/                build_state_party_panel.py   -> state party panel + decade predictors
                    build_party_panel.py         -> county presidential panel
                    inspect_netmigration.py      -> profiles the APL file, emits dictionary
out/                generated panels and dictionaries
```

## Status

Done: both party datasets acquired, validated, and built into analysis-ready panels.
Blocked: the migration file itself, pending a manual download (section 1).
Next, once that file lands: run the inspector, pin the column mapping, merge county
migration onto `state_party_by_decade.csv` via state FIPS, and settle the four issues
in section 4 before estimating anything.
