"""Harmonise county-level presidential returns into one long panel.

Sources (all from tonmcg/US_County_Level_Election_Results_08-24):
  US_County_Level_Presidential_Results_08-16.csv  -> 2008, 2012
  2016_US_County_Level_Presidential_Results.csv   -> 2016
  2020_US_County_Level_Presidential_Results.csv   -> 2020
  2024_US_County_Level_Presidential_Results.csv   -> 2024

The three per-year files and the wide 08-16 file disagree on column names and on
FIPS formatting (some numeric, some already zero-padded), so each is read with an
explicit spec and normalised to a common schema.

Output: out/party_panel_county.csv, one row per (fips, year).
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ELECTIONS = ROOT / "data" / "elections"
OUT = ROOT / "out"

STATE_FIPS = {
    "01": "Alabama", "02": "Alaska", "04": "Arizona", "05": "Arkansas",
    "06": "California", "08": "Colorado", "09": "Connecticut", "10": "Delaware",
    "11": "District of Columbia", "12": "Florida", "13": "Georgia", "15": "Hawaii",
    "16": "Idaho", "17": "Illinois", "18": "Indiana", "19": "Iowa",
    "20": "Kansas", "21": "Kentucky", "22": "Louisiana", "23": "Maine",
    "24": "Maryland", "25": "Massachusetts", "26": "Michigan", "27": "Minnesota",
    "28": "Mississippi", "29": "Missouri", "30": "Montana", "31": "Nebraska",
    "32": "Nevada", "33": "New Hampshire", "34": "New Jersey", "35": "New Mexico",
    "36": "New York", "37": "North Carolina", "38": "North Dakota", "39": "Ohio",
    "40": "Oklahoma", "41": "Oregon", "42": "Pennsylvania", "44": "Rhode Island",
    "45": "South Carolina", "46": "South Dakota", "47": "Tennessee", "48": "Texas",
    "49": "Utah", "50": "Vermont", "51": "Virginia", "53": "Washington",
    "54": "West Virginia", "55": "Wisconsin", "56": "Wyoming",
}


def _fips(series: pd.Series) -> pd.Series:
    """Coerce a FIPS column to a 5-character zero-padded string."""
    return series.astype(str).str.strip().str.split(".").str[0].str.zfill(5)


def _load_wide_08_16() -> pd.DataFrame:
    """The 08-16 file is wide: one row per county, one column block per year."""
    df = pd.read_csv(ELECTIONS / "US_County_Level_Presidential_Results_08-16.csv")
    df["fips"] = _fips(df["fips_code"])
    frames = []
    for year in (2008, 2012):
        frames.append(
            pd.DataFrame({
                "fips": df["fips"],
                "county_name": df["county"],
                "year": year,
                "votes_dem": df[f"dem_{year}"],
                "votes_gop": df[f"gop_{year}"],
                "total_votes": df[f"total_{year}"],
            })
        )
    return pd.concat(frames, ignore_index=True)


def _load_long(filename: str, year: int, fips_col: str) -> pd.DataFrame:
    df = pd.read_csv(ELECTIONS / filename)
    out = pd.DataFrame({
        "fips": _fips(df[fips_col]),
        "county_name": df["county_name"],
        "year": year,
        "votes_dem": df["votes_dem"],
        "votes_gop": df["votes_gop"],
        "total_votes": df["total_votes"],
    })
    return out


def build() -> pd.DataFrame:
    parts = [
        _load_wide_08_16(),
        _load_long("2016_US_County_Level_Presidential_Results.csv", 2016, "combined_fips"),
        _load_long("2020_US_County_Level_Presidential_Results.csv", 2020, "county_fips"),
        _load_long("2024_US_County_Level_Presidential_Results.csv", 2024, "county_fips"),
    ]
    panel = pd.concat(parts, ignore_index=True)

    panel["state_fips"] = panel["fips"].str[:2]
    panel["state"] = panel["state_fips"].map(STATE_FIPS)

    # Two-party shares: the question of interest is partisan lean, and third-party
    # totals are inconsistently reported across the source files.
    two_party = panel["votes_dem"] + panel["votes_gop"]
    panel["dem_share_2p"] = panel["votes_dem"] / two_party
    panel["gop_share_2p"] = panel["votes_gop"] / two_party
    panel["margin_2p"] = panel["dem_share_2p"] - panel["gop_share_2p"]
    panel["winner"] = pd.Series(
        ["DEM"] * len(panel), index=panel.index
    ).where(panel["margin_2p"] > 0, "GOP")
    panel.loc[panel["margin_2p"].isna(), "winner"] = pd.NA

    panel = panel.sort_values(["fips", "year"]).reset_index(drop=True)
    return panel


def report(panel: pd.DataFrame) -> None:
    print(f"rows: {len(panel)}  counties: {panel['fips'].nunique()}")
    print("\nper-year coverage:")
    print(panel.groupby("year").agg(
        counties=("fips", "nunique"),
        unmapped_state=("state", lambda s: s.isna().sum()),
        missing_margin=("margin_2p", lambda s: s.isna().sum()),
    ))
    dupes = panel.duplicated(["fips", "year"]).sum()
    print(f"\nduplicate (fips, year) rows: {dupes}")
    print("\nnational two-party Dem share by year (vote-weighted):")
    agg = panel.groupby("year")[["votes_dem", "votes_gop"]].sum()
    print((agg["votes_dem"] / (agg["votes_dem"] + agg["votes_gop"])).round(4))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    panel = build()
    report(panel)
    dest = OUT / "party_panel_county.csv"
    panel.to_csv(dest, index=False)
    print(f"\nwrote {dest}")
