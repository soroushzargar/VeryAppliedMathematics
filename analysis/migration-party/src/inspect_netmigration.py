"""Inspect and normalise the UW Applied Population Lab net-migration file.

The APL host (netmigration.wisc.edu) is blocked by this session's egress policy,
so the file has to be fetched manually and dropped into data/netmigration/.
See the README for the download instructions.

Usage:
    python3 src/inspect_netmigration.py data/netmigration/NME_1020_data_beta.zip

The script makes no assumption about the exact layout: it unpacks whatever it is
given, profiles every table it finds, and writes a data dictionary to
out/netmigration_dictionary.md. Run it first, read the dictionary, then wire the
normaliser below to the columns it actually reports.
"""

import sys
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
RAW = ROOT / "data" / "netmigration"

# Column-name fragments that commonly mark each role in APL/ICPSR migration
# extracts. Used only to *suggest* a mapping — always confirm against the
# generated dictionary.
HINTS = {
    "geography": ["fips", "geoid", "stcofips", "county", "state", "cofips"],
    "period": ["decade", "period", "year", "census"],
    "age": ["age", "cohort", "agegrp"],
    "sex": ["sex", "male", "female", "gender"],
    "race": ["race", "hisp", "origin", "ethnic"],
    "measure": ["netmig", "net_mig", "nm", "rate", "r1", "migrants", "pop"],
}


def unpack(path: Path) -> list[Path]:
    """Return a list of tabular files, unzipping first if needed."""
    if path.is_dir():
        return sorted(
            p for p in path.rglob("*")
            if p.suffix.lower() in {".csv", ".txt", ".tsv", ".xlsx", ".xls", ".dta"}
        )
    if path.suffix.lower() == ".zip":
        dest = RAW / path.stem
        dest.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
            print(f"archive contains {len(names)} entries:")
            for n in names:
                print(f"  {n}")
            zf.extractall(dest)
        return unpack(dest)
    return [path]


def read_any(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    if suffix == ".dta":
        return pd.read_stata(path)
    # Let pandas sniff the delimiter for .txt/.tsv; keep everything as string on
    # the first pass so FIPS codes do not lose their leading zeros.
    sep = "\t" if suffix in {".tsv", ".txt"} else ","
    return pd.read_csv(path, sep=sep, dtype=str, low_memory=False)


def guess_role(column: str) -> str:
    lowered = column.lower()
    for role, fragments in HINTS.items():
        if any(f in lowered for f in fragments):
            return role
    return "?"


def profile(df: pd.DataFrame, name: str) -> str:
    lines = [f"## `{name}`", "", f"{len(df):,} rows x {len(df.columns)} columns", ""]
    lines += ["| column | guessed role | non-null | distinct | examples |",
              "| --- | --- | ---: | ---: | --- |"]
    for col in df.columns:
        series = df[col]
        distinct = series.nunique(dropna=True)
        # Show the actual value set for low-cardinality columns: that is what
        # reveals the age-group, sex and race coding schemes.
        if distinct <= 25:
            examples = ", ".join(sorted(str(v) for v in series.dropna().unique())[:25])
        else:
            examples = ", ".join(str(v) for v in series.dropna().head(3)) + ", ..."
        examples = examples.replace("|", "\\|")[:300]
        lines.append(
            f"| `{col}` | {guess_role(col)} | {series.notna().sum():,} | {distinct:,} | {examples} |"
        )
    lines += ["", "First rows:", "", "```", df.head(8).to_string(), "```", ""]
    return "\n".join(lines)


def main(target: str) -> None:
    path = Path(target)
    if not path.exists():
        sys.exit(
            f"{path} not found.\n"
            "Download the file manually (see README: 'Getting the migration data') "
            f"and place it under {RAW}."
        )

    files = unpack(path)
    if not files:
        sys.exit(f"no tabular files found under {path}")

    OUT.mkdir(exist_ok=True)
    doc = ["# Net-migration file: data dictionary", "",
           f"Generated from `{path}`.", ""]
    for f in files:
        print(f"profiling {f} ...")
        try:
            df = read_any(f)
        except Exception as exc:  # noqa: BLE001 - report and continue
            doc.append(f"## `{f.name}`\n\ncould not read: {exc}\n")
            continue
        doc.append(profile(df, f.name))

    dest = OUT / "netmigration_dictionary.md"
    dest.write_text("\n".join(doc))
    print(f"\nwrote {dest}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(RAW))
