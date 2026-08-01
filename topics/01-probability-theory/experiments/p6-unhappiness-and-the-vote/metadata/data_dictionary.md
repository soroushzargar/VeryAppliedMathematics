# Data Dictionary — `data/processed/elections_panel.csv`

One row per national parliamentary election that has a preceding election, an
identifiable government, and Eurobarometer wellbeing data at both lags.

| Column | Type | Meaning |
|---|---|---|
| `country` | str | Country name (ParlGov spelling) |
| `election_date` | date | Date of the election |
| `year` | int | Election year |
| `prev_election_date` | date | Previous national parliamentary election, same country |
| `n_parties` | int | Parties with a result at this election |
| `happy_near`, `happy_far` | float | Happiness share at t−1 and t−3 (%) |
| `happy_t1`…`happy_t4` | float | Happiness share at each lag; NaN where unobserved |
| `d_happy` | float | `happy_near − happy_far` (pp). Negative = wellbeing fell |
| `inc_share_now`, `inc_share_prev` | float | Combined vote share of the governing parties, now and at the previous election (%) |
| `d_inc` | float | `inc_share_now − inc_share_prev` (pp) |
| `inc_n_parties` | int | Number of parties in the outgoing government |
| `inc_gone_share_prev` | float | Previous vote share held by governing parties that did not contest this election (pp) |
| `inc_lr` | float | Vote-weighted mean ParlGov `left_right` of the outgoing government (0–10) |
| `right_now`, `right_prev` | float | Combined vote share of Conservative + Right-wing families |
| `right_lr_now`, `right_lr_prev` | float | Combined vote share of parties with `left_right ≥ 6.5` |
| `d_right`, `d_right_lr` | float | Corresponding changes (pp) |
| `total_share_now` | float | Sum of all party vote shares at this election; validation check |
| `happy_fell` | 0/1 | `d_happy < 0` |
| `inc_lost` | 0/1 | `d_inc < 0` |
| `right_gained` | 0/1 | `d_right > 0` |
| `right_lr_gained` | 0/1 | `d_right_lr > 0` |
| `inc_is_right` | 0/1 | `inc_lr ≥ 6.5`; missing where no score available |
| `inc_clean` | 0/1 | No governing party above 1pp failed to contest again |
