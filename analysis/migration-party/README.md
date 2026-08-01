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

## 2. The party data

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

### What is still missing

Presidential returns only reach back to 2008, which covers **one and a half** of the
seven migration decades. Extending to 1950 needs historical county returns
(ICPSR 8611 / Dave Leip's atlas), and any *state*-level governing measure —
governor's party, legislative control — needs a source like the Correlates of State
Policy Project or Klarner's state partisan-balance data. None of those hosts are
reachable from this session either.

## 3. Open design question

"The party governing that part" is not yet pinned down, and the choice drives
everything downstream. See the discussion in the conversation — the candidates are
county partisan lean (a *preference* measure, not a governing one), state
governorship / legislative control (genuinely governing, but state-level, so all
within-state variation is lost), or federal administration (national, so it
identifies nothing cross-sectionally without an interaction).

The decadal structure of the migration data also means "at collection" and "five
years before" both fall inside a single measurement window — so the lag has to be
framed against the *start* of the decade rather than against two distinct
observations.

## Layout

```
data/elections/     county presidential returns 2008-2024 (committed)
data/netmigration/  empty - drop the APL file here (blocked from this session)
src/                build_party_panel.py, inspect_netmigration.py
out/                generated panels and dictionaries
```
