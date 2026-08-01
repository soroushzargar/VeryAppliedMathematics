"""
Stage 3 --- data acquisition for P6 (Unhappiness and the Vote).

Clones the two public sources into data/raw/ and records exactly what was
retrieved, when, and at which commit. Raw files are never modified afterwards.

Both sources are public GitHub repositories, which is what makes this project
runnable in a restricted network environment: the original hosts (parlgov.org,
ourworldindata.org) are not reachable from the analysis container, but these
mirrors are.

Run:  python3 src/00_acquire.py
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

SOURCES = {
    "parlgov": {
        "url": "https://github.com/hdigital/parlgov.git",
        "description": (
            "ParlGov (Doering & Manow) -- parties, elections and cabinets for "
            "European and OECD democracies. GitHub mirror of parlgov.org."
        ),
        # Only this subtree is needed; the repo also carries a website.
        "keep": "public/data/parlgov-development_csv-utf-8",
    },
    "owid": {
        "url": "https://github.com/owid/owid-datasets.git",
        "description": (
            "Our World in Data dataset archive. We use only the Eurobarometer "
            "life-satisfaction series."
        ),
        "keep": "datasets/Life satisfaction – Eurobarometer (2017)",
    },
}


def run(cmd, **kw):
    """Run a command, failing loudly. We never silently swallow errors here."""
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def acquire(name, spec):
    dest = RAW / name
    if dest.exists():
        print(f"[skip] {name} already present at {dest}")
    else:
        print(f"[clone] {name} <- {spec['url']}")
        # Blobless + no-checkout keeps the download small; we then materialise
        # only the subtree we actually use.
        run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout",
             spec["url"], str(dest)])
        run(["git", "checkout", "HEAD", "--", spec["keep"]], cwd=dest)

    sha = run(["git", "rev-parse", "HEAD"], cwd=dest).stdout.strip()
    when = run(["git", "log", "-1", "--format=%ad", "--date=short"],
               cwd=dest).stdout.strip()
    return {
        "source": name,
        "url": spec["url"],
        "description": spec["description"],
        "subtree_used": spec["keep"],
        "commit": sha,
        "commit_date": when,
        "retrieved_on": date.today().isoformat(),
    }


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    provenance = [acquire(n, s) for n, s in SOURCES.items()]

    out = ROOT / "metadata" / "provenance.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(provenance, indent=2) + "\n")
    print(f"\n[ok] provenance written to {out}")
    for p in provenance:
        print(f"  {p['source']:9s} {p['commit'][:12]}  ({p['commit_date']})")


if __name__ == "__main__":
    sys.exit(main())
