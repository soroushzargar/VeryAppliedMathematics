"""
Stage 3 --- build the election panel for P6 (Unhappiness and the Vote).

Turns two raw sources into one tidy table with a single row per election:

    data/processed/elections_panel.csv

Every analytical choice made here is listed in metadata/decision_log.md and is
re-stated in comments at the point where it happens. Nothing is dropped
silently: exclusions are counted and written to metadata/exclusions.csv.

Run:  python3 src/01_build_panel.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PG = ROOT / "data" / "raw" / "parlgov" / "public" / "data" / "parlgov-development_csv-utf-8"
OWID = (ROOT / "data" / "raw" / "owid" / "datasets"
        / "Life satisfaction – Eurobarometer (2017)"
        / "Life satisfaction – Eurobarometer (2017).csv")
OUT = ROOT / "data" / "processed" / "elections_panel.csv"

# --- Analytical parameters (every one of these is a fork; see 02_analyse.py,
# --- which re-runs the whole pipeline across the grid of alternatives) -------

# A party counts as "right" if ParlGov assigns it one of these families.
# 'Conservative' is the mainstream right; 'Right-wing' is ParlGov's label for
# the far/radical right. Both are included because the requested hypothesis
# ("people vote more for conservatives") does not distinguish them.
RIGHT_FAMILIES = {"Conservative", "Right-wing"}

# ParlGov's left_right scale runs 0-10. Used only for the robustness definition
# of "right" and to classify whether the incumbent was itself right-wing.
RIGHT_LR_CUTOFF = 6.5

# Well-being is compared between these two lags (in years) before the election.
# t-1 rather than t avoids using a happiness reading taken after the election.
HAPPY_LAG_NEAR, HAPPY_LAG_FAR = 1, 3

exclusions = []


def note_exclusion(stage, n, reason):
    exclusions.append({"stage": stage, "n_dropped": n, "reason": reason})
    print(f"  [drop] {n:4d} at '{stage}': {reason}")


def load_sources():
    elec = pd.read_csv(PG / "view_election.csv", low_memory=False)
    party = pd.read_csv(PG / "view_party.csv", low_memory=False)
    cab = pd.read_csv(PG / "view_cabinet.csv", low_memory=False)
    hap = pd.read_csv(OWID)

    # ParlGov's election view mixes national parliamentary elections with
    # European Parliament elections. Only the former can turn a government out.
    n_before = len(elec)
    elec = elec[elec["election_type"] == "parliament"].copy()
    note_exclusion("election_type", n_before - len(elec),
                   "European Parliament rows removed; national elections only")

    elec["election_date"] = pd.to_datetime(elec["election_date"])
    cab["start_date"] = pd.to_datetime(cab["start_date"])

    hap = hap.rename(columns={
        "Entity": "country_name", "Year": "year",
        "Share of people who are happy (Eurobarometer 2017)": "happy_share"})
    hap = hap[hap["country_name"] != "European Union"]  # aggregate, not a country
    return elec, party, cab, hap


def build_party_lookup(party):
    """party_id -> family and left-right position (time-invariant in ParlGov)."""
    lut = party[["party_id", "family_name", "left_right"]].drop_duplicates("party_id")
    lut = lut.set_index("party_id")
    lut["is_right_family"] = lut["family_name"].isin(RIGHT_FAMILIES)
    lut["is_right_lr"] = lut["left_right"] >= RIGHT_LR_CUTOFF
    return lut


def incumbent_parties(cab, country, election_date, exclude_caretaker=False):
    """
    Parties governing immediately BEFORE `election_date`.

    ParlGov lists every parliamentary party on every cabinet row and flags the
    governing ones with cabinet_party == 1. The incumbent at an election is
    therefore the set of flagged parties in the most recent cabinet that had
    already started when the election was held.
    """
    c = cab[(cab["country_name"] == country) & (cab["start_date"] < election_date)]
    if exclude_caretaker:
        c = c[c["caretaker"] == 0]
    if c.empty:
        return None
    latest = c[c["start_date"] == c["start_date"].max()]
    gov = latest[latest["cabinet_party"] == 1]["party_id"].unique()
    return set(gov) if len(gov) else None


def combined_share(rows, party_ids):
    """Total vote share of a set of parties at one election (absent party = 0)."""
    return float(rows[rows["party_id"].isin(party_ids)]["vote_share"].sum())


def main():
    print("Loading sources...")
    elec, party, cab, hap = load_sources()
    lut = build_party_lookup(party)

    happy = {(r.country_name, int(r.year)): r.happy_share
             for r in hap.itertuples()}
    happy_countries = {c for c, _ in happy}

    # One row per (country, election_date); party rows are grouped underneath.
    elections = (elec[["country_name", "election_date"]]
                 .drop_duplicates()
                 .sort_values(["country_name", "election_date"])
                 .reset_index(drop=True))
    print(f"  {len(elections)} distinct parliamentary elections in ParlGov")

    by_election = {k: v for k, v in elec.groupby(["country_name", "election_date"])}

    records, skipped = [], {"no_prev": 0, "no_happy": 0, "no_incumbent": 0,
                            "not_eb_country": 0, "out_of_window": 0}

    for country, grp in elections.groupby("country_name"):
        dates = list(grp["election_date"])
        for i, d in enumerate(dates):
            year = d.year

            if country not in happy_countries:
                skipped["not_eb_country"] += 1
                continue
            # Eurobarometer coverage is 1973-2016; require both lags to exist.
            if not (1974 <= year <= 2016):
                skipped["out_of_window"] += 1
                continue
            h_near = happy.get((country, year - HAPPY_LAG_NEAR))
            h_far = happy.get((country, year - HAPPY_LAG_FAR))
            if h_near is None or h_far is None:
                skipped["no_happy"] += 1
                continue
            if i == 0:
                skipped["no_prev"] += 1  # no previous election to compare against
                continue

            prev_d = dates[i - 1]
            now = by_election[(country, d)]
            prev = by_election[(country, prev_d)]

            gov = incumbent_parties(cab, country, d)
            if not gov:
                skipped["no_incumbent"] += 1
                continue

            inc_now = combined_share(now, gov)
            inc_prev = combined_share(prev, gov)

            # How much of the incumbent's previous support belongs to parties
            # that did not contest the new election at all? A party that
            # dissolves shows a mechanical fall to zero, which is not the same
            # phenomenon as being voted out. Recorded, not silently dropped.
            contesting = set(now["party_id"])
            gone = gov - contesting
            gone_share_prev = combined_share(prev, gone)

            right_f = lut.index[lut["is_right_family"]]
            right_lr = lut.index[lut["is_right_lr"]]

            # Was the outgoing government itself right-wing? Vote-weighted mean
            # left_right of its parties at the previous election.
            gov_rows = prev[prev["party_id"].isin(gov)]
            w = gov_rows["vote_share"].to_numpy(dtype=float)
            lr = gov_rows["party_id"].map(lut["left_right"]).to_numpy(dtype=float)
            ok = ~np.isnan(lr) & (w > 0)
            gov_lr = float(np.average(lr[ok], weights=w[ok])) if ok.any() else np.nan

            records.append({
                "country": country,
                "election_date": d.date().isoformat(),
                "year": year,
                "prev_election_date": prev_d.date().isoformat(),
                "n_parties": len(now),
                "happy_near": h_near,
                "happy_far": h_far,
                "d_happy": h_near - h_far,
                # Extra lags so 02_analyse.py can vary the comparison window
                # without changing the sample. Missing lags stay NaN and the
                # affected fork simply reports a smaller n.
                "happy_t1": happy.get((country, year - 1), np.nan),
                "happy_t2": happy.get((country, year - 2), np.nan),
                "happy_t3": happy.get((country, year - 3), np.nan),
                "happy_t4": happy.get((country, year - 4), np.nan),
                "inc_share_now": inc_now,
                "inc_share_prev": inc_prev,
                "d_inc": inc_now - inc_prev,
                "inc_n_parties": len(gov),
                "inc_gone_share_prev": gone_share_prev,
                "inc_lr": gov_lr,
                "right_now": combined_share(now, right_f),
                "right_prev": combined_share(prev, right_f),
                "right_lr_now": combined_share(now, right_lr),
                "right_lr_prev": combined_share(prev, right_lr),
                "total_share_now": float(now["vote_share"].sum()),
            })

    for k, v in skipped.items():
        if v:
            note_exclusion("linkage", v, k)

    df = pd.DataFrame(records)
    df["d_right"] = df["right_now"] - df["right_prev"]
    df["d_right_lr"] = df["right_lr_now"] - df["right_lr_prev"]

    # --- Binary variables the analysis actually tests ------------------------
    df["happy_fell"] = (df["d_happy"] < 0).astype(int)
    df["inc_lost"] = (df["d_inc"] < 0).astype(int)
    df["right_gained"] = (df["d_right"] > 0).astype(int)
    df["right_lr_gained"] = (df["d_right_lr"] > 0).astype(int)
    df["inc_is_right"] = (df["inc_lr"] >= RIGHT_LR_CUTOFF).astype("Int64")
    # Elections where every governing party contested again, so the incumbent's
    # change in vote share reflects voters rather than party dissolution.
    df["inc_clean"] = (df["inc_gone_share_prev"] <= 1).astype(int)

    # --- Validation ---------------------------------------------------------
    print("\nValidation:")
    dup = df.duplicated(["country", "election_date"]).sum()
    print(f"  duplicate (country, election): {dup}")
    assert dup == 0, "duplicate elections in panel"

    odd = df[(df["total_share_now"] < 90) | (df["total_share_now"] > 101)]
    print(f"  elections whose party vote shares do not sum to ~100: {len(odd)}")
    if len(odd):
        print(odd[["country", "election_date", "total_share_now"]]
              .to_string(index=False, max_rows=12))

    diss = (df["inc_gone_share_prev"] > 1).sum()
    print(f"  elections where an incumbent party (>1pp) did not contest again: {diss}")
    print(f"  missing incumbent left-right score: {df['inc_lr'].isna().sum()}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    pd.DataFrame(exclusions).to_csv(ROOT / "metadata" / "exclusions.csv", index=False)

    print(f"\n[ok] panel written: {OUT}")
    print(f"  {len(df)} elections, {df['country'].nunique()} countries, "
          f"{df['year'].min()}-{df['year'].max()}")
    print(f"  happiness fell before {df['happy_fell'].sum()} of them")
    print(f"  incumbent lost vote share in {df['inc_lost'].sum()}")
    print(f"  right gained vote share in {df['right_gained'].sum()}")


if __name__ == "__main__":
    main()
