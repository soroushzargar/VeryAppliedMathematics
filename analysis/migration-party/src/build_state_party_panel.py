"""Build the state-government partisan-control panel and the decade predictor table.

Source: Klarner, "Partisan Balance for State Government" (1934-2011), obtained from
the replication archive of carlislerainey/asking-acting (`data/raw/`), since the
canonical hosts are unreachable from this environment.

Coding, verified against known governors (see validate()):
    govparty_c   1 = Democratic governor, 0 = Republican, 0.5 = other/split
    leg_cont     1 = Democrats control both chambers, 0 = Republicans, 0.5 = split
    split_leg    1 = the two chambers are held by different parties

Design: net migration is measured over a decade; the predictor is state partisan
control five years before the decade's midpoint, which is exactly the decade's
start year. So the 1950-60 migration window is predicted by control in 1950, and
so on through 2010.

Outputs:
    out/state_party_panel.csv       state x year, all derived measures
    out/state_party_by_decade.csv   state x decade, predictor row only
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
SRC = ROOT / "data" / "state" / "klarner-partisan-balance.csv"

# (decade_start, decade_end); the predictor is measured at decade_start.
DECADES = [(y, y + 10) for y in range(1950, 2020, 10)]

PARTY_LABEL = {1.0: "DEM", 0.0: "REP", 0.5: "OTHER"}


def load() -> pd.DataFrame:
    keep = [
        "year", "state", "fips", "govparty_c", "leg_cont", "split_leg",
        "sen_dem_in_sess", "sen_rep_in_sess", "hs_dem_in_sess", "hs_rep_in_sess",
    ]
    df = pd.read_csv(SRC, usecols=lambda c: c in keep)
    df["state_fips"] = df["fips"].astype("Int64").astype(str).str.zfill(2)
    return df


def derive(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["gov_party"] = df["govparty_c"].map(PARTY_LABEL)

    # Chamber Democratic shares among the two major parties. Nebraska's unicameral
    # legislature is nonpartisan and is NaN throughout by construction.
    sen_two = df["sen_dem_in_sess"] + df["sen_rep_in_sess"]
    hs_two = df["hs_dem_in_sess"] + df["hs_rep_in_sess"]
    df["senate_dem_share"] = df["sen_dem_in_sess"] / sen_two.where(sen_two > 0)
    df["house_dem_share"] = df["hs_dem_in_sess"] / hs_two.where(hs_two > 0)
    df["leg_dem_share"] = df[["senate_dem_share", "house_dem_share"]].mean(axis=1)

    # Unified control: governor and both chambers in the same hands.
    df["unified_dem"] = ((df["govparty_c"] == 1) & (df["leg_cont"] == 1)).astype(float)
    df["unified_rep"] = ((df["govparty_c"] == 0) & (df["leg_cont"] == 0)).astype(float)
    df.loc[df["govparty_c"].isna() | df["leg_cont"].isna(),
           ["unified_dem", "unified_rep"]] = pd.NA

    # A single continuous index in [0, 1] toward Democratic control, weighting the
    # governorship equally against the legislature as a whole. Useful when a
    # three-level categorical is too coarse for a regression.
    df["dem_control_index"] = df[["govparty_c", "leg_dem_share"]].mean(axis=1)
    return df


def by_decade(panel: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for start, end in DECADES:
        snap = panel[panel["year"] == start].copy()
        snap["decade_start"] = start
        snap["decade_end"] = end
        snap["decade"] = f"{start}-{end}"
        rows.append(snap)
    out = pd.concat(rows, ignore_index=True)
    cols = ["decade", "decade_start", "decade_end", "state", "state_fips", "year",
            "gov_party", "govparty_c", "leg_cont", "split_leg",
            "senate_dem_share", "house_dem_share", "leg_dem_share",
            "unified_dem", "unified_rep", "dem_control_index"]
    return out[cols].sort_values(["decade_start", "state"]).reset_index(drop=True)


def validate(panel: pd.DataFrame) -> None:
    """Assert the party coding against governors whose party is not in dispute."""
    known = [("California", 1970, "REP"), ("California", 1978, "DEM"),
             ("New York", 1970, "REP"), ("Texas", 1990, "REP"),
             ("Alabama", 1939, "DEM"), ("Michigan", 2005, "DEM")]
    for state, year, expected in known:
        row = panel[(panel["state"] == state) & (panel["year"] == year)]
        actual = row["gov_party"].iloc[0]
        assert actual == expected, f"{state} {year}: got {actual}, expected {expected}"
    print(f"party coding validated against {len(known)} known governorships")

    # Statehood: Alaska and Hawaii must not carry party data before 1959/1960.
    for state, first in [("Alaska", 1959), ("Hawaii", 1960)]:
        early = panel[(panel["state"] == state) & (panel["year"] < first)]
        assert early["govparty_c"].isna().all(), f"{state} has party data pre-statehood"
    print("pre-statehood rows for Alaska and Hawaii are correctly empty")


def report(panel: pd.DataFrame, dec: pd.DataFrame) -> None:
    print(f"\npanel: {len(panel)} rows, {panel['state'].nunique()} states, "
          f"{panel['year'].min()}-{panel['year'].max()}")
    covered = panel.groupby("year")["govparty_c"].count()
    last_full = covered[covered >= 50].index.max()
    print(f"last year with all 50 states covered: {last_full}")

    print("\npredictor table, by decade:")
    print(dec.groupby("decade").agg(
        states=("state", "nunique"),
        gov_missing=("govparty_c", lambda s: s.isna().sum()),
        leg_missing=("leg_cont", lambda s: s.isna().sum()),
        dem_govs=("gov_party", lambda s: (s == "DEM").sum()),
        rep_govs=("gov_party", lambda s: (s == "REP").sum()),
    ).to_string())


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    panel = derive(load())
    validate(panel)
    dec = by_decade(panel)
    report(panel, dec)

    panel.to_csv(OUT / "state_party_panel.csv", index=False)
    dec.to_csv(OUT / "state_party_by_decade.csv", index=False)
    print(f"\nwrote {OUT / 'state_party_panel.csv'}")
    print(f"wrote {OUT / 'state_party_by_decade.csv'}")
