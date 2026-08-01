"""
Stage 6 --- analysis for P6 (Unhappiness and the Vote).

Every statistic here is implemented directly from the Lecture 1 formulas, with
no statistics library, so that each number can be traced to a slide:

  Phi                      -- Gaussian CDF, used everywhere via the CLT (S7)
  prop_ci                  -- CLT confidence interval for a proportion (S11.2)
  two_proportion_test      -- pooled two-sample z-test (S13, S16.1)
  cluster_bootstrap        -- bootstrap resampling COUNTRIES, not elections (S11.3)
  min_detectable_diff      -- the sample-size formula (S16.2) solved for Delta
  bonferroni / bh          -- multiplicity corrections (S17.2)

The primary analysis was specified in PROPOSALS.md Part I before any of it was
run: comparison window t-1 vs t-3, "fell" means any decrease, "right" means
ParlGov family in {Conservative, Right-wing}, full sample. Everything beyond
that is labelled exploratory and enters the multiplicity grid.

Run:  python3 src/02_analyse.py
"""

import math
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "data" / "processed" / "elections_panel.csv"
TABLES = ROOT / "outputs" / "tables"

SEED = 20260801
B_BOOT = 10000


# ---------------------------------------------------------------- primitives

def Phi(z):
    """Standard normal CDF (Lecture 1, S7). math.erf keeps this dependency-free."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def prop_ci(k, n, alpha=0.05):
    """CLT-based confidence interval for a proportion (S11.2)."""
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    z = 1.959963984540054  # z_{0.025}
    se = math.sqrt(p * (1 - p) / n)
    return p, p - z * se, p + z * se


def two_proportion_test(k1, n1, k2, n2):
    """
    Pooled two-sample z-test for equality of proportions (S13, S16.1).

    Group 1 is the exposed group ("happiness fell"), group 2 the comparison.
    Returns the difference p1 - p2, the z statistic and a two-sided p-value.
    """
    if n1 == 0 or n2 == 0:
        return dict(p1=float("nan"), p2=float("nan"), diff=float("nan"),
                    z=float("nan"), p=float("nan"), n1=n1, n2=n2)
    p1, p2 = k1 / n1, k2 / n2
    pbar = (k1 + k2) / (n1 + n2)
    se = math.sqrt(pbar * (1 - pbar) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se if se > 0 else float("nan")
    p = 2 * (1 - Phi(abs(z))) if se > 0 else float("nan")
    return dict(p1=p1, p2=p2, diff=p1 - p2, z=z, p=p, n1=n1, n2=n2,
                k1=k1, k2=k2)


def min_detectable_diff(n1, n2, pbar, alpha=0.05, power=0.80):
    """
    Lecture S16.2 solved for Delta instead of n.

    n ~ 2 pbar(1-pbar)(z_{alpha/2} + z_beta)^2 / Delta^2, with the two arms
    combined through their harmonic mean so unequal arms are handled honestly.
    """
    if n1 == 0 or n2 == 0:
        return float("nan")
    z_a2, z_b = 1.959963984540054, 0.8416212335729143
    n_eff = 2 / (1 / n1 + 1 / n2)  # harmonic mean per-arm size
    return math.sqrt(2 * pbar * (1 - pbar) * (z_a2 + z_b) ** 2 / n_eff)


def cluster_bootstrap(df, exposure, outcome, b=B_BOOT, seed=SEED):
    """
    Percentile bootstrap CI for the difference in proportions, resampling
    COUNTRIES with replacement (S11.3).

    Elections within a country are not independent draws -- the same electorate,
    party system and government sequence recur -- so the resampling unit must be
    the country, not the election. Resampling elections would understate the
    uncertainty.
    """
    rng = np.random.default_rng(seed)
    countries = df["country"].unique()
    groups = {c: df[df["country"] == c] for c in countries}
    diffs = []
    for _ in range(b):
        pick = rng.choice(countries, size=len(countries), replace=True)
        sample = pd.concat([groups[c] for c in pick], ignore_index=True)
        e = sample[exposure].to_numpy()
        o = sample[outcome].to_numpy()
        n1, n2 = (e == 1).sum(), (e == 0).sum()
        if n1 == 0 or n2 == 0:
            continue
        diffs.append(o[e == 1].mean() - o[e == 0].mean())
    if not diffs:
        return float("nan"), float("nan"), 0
    return float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5)), len(diffs)


def cluster_bootstrap_mean(df, exposure, outcome, b=B_BOOT, seed=SEED):
    """Same country-level resampling as above, for a difference in means."""
    rng = np.random.default_rng(seed)
    countries = df["country"].unique()
    groups = {c: df[df["country"] == c] for c in countries}
    diffs = []
    for _ in range(b):
        pick = rng.choice(countries, size=len(countries), replace=True)
        sample = pd.concat([groups[c] for c in pick], ignore_index=True)
        e = sample[exposure].to_numpy()
        o = sample[outcome].to_numpy(dtype=float)
        if (e == 1).sum() == 0 or (e == 0).sum() == 0:
            continue
        diffs.append(o[e == 1].mean() - o[e == 0].mean())
    if not diffs:
        return float("nan"), float("nan")
    return float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))


def bonferroni(pvals, alpha=0.05):
    m = len(pvals)
    return [p * m <= alpha for p in pvals], alpha / m


def benjamini_hochberg(pvals, alpha=0.05):
    """BH step-up procedure controlling the FDR (S17 remark)."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    reject = [False] * m
    kmax = 0
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= alpha * rank / m:
            kmax = rank
    for rank, i in enumerate(order, start=1):
        if rank <= kmax:
            reject[i] = True
    return reject


def crosstab(df, exposure, outcome):
    e = df[exposure].to_numpy()
    o = df[outcome].to_numpy()
    return two_proportion_test(int(o[e == 1].sum()), int((e == 1).sum()),
                               int(o[e == 0].sum()), int((e == 0).sum()))


def fmt(r, label):
    return (f"{label:<46s} "
            f"P(.|fell)={r['p1']:.3f} (n={r['n1']:3d})   "
            f"P(.|rose)={r['p2']:.3f} (n={r['n2']:3d})   "
            f"diff={r['diff']:+.3f}   z={r['z']:+.2f}   p={r['p']:.3f}")


# ------------------------------------------------------------------ analyses

def main():
    TABLES.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(PANEL)
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    say("=" * 100)
    say("P6 --- UNHAPPINESS AND THE VOTE")
    say("=" * 100)
    say(f"Sample: {len(df)} elections, {df['country'].nunique()} countries, "
        f"{df['year'].min()}-{df['year'].max()}")
    say(f"Bootstrap: {B_BOOT} resamples of countries, seed {SEED}")
    say()

    # ---- 0. Base rates -----------------------------------------------------
    say("-" * 100)
    say("0. BASE RATES  (what happens at a typical election, ignoring happiness)")
    say("-" * 100)
    for col, label in [("happy_fell", "happiness fell before the election"),
                       ("inc_lost", "incumbent parties lost vote share"),
                       ("right_gained", "right parties gained vote share")]:
        p, lo, hi = prop_ci(int(df[col].sum()), len(df))
        say(f"  {label:<42s} {df[col].sum():3d}/{len(df)}  = {p:.3f}  "
            f"95% CI [{lo:.3f}, {hi:.3f}]")
    say()
    say("  The incumbent base rate is the single most important number here: losing")
    say("  vote share is what incumbents normally do, whatever the mood of the country.")
    say()

    # ---- 1. Power, computed before interpreting anything --------------------
    say("-" * 100)
    say("1. WHAT THIS DESIGN CAN DETECT  (S16.2 inverted, alpha=0.05, power=0.80)")
    say("-" * 100)
    n1, n2 = int((df.happy_fell == 1).sum()), int((df.happy_fell == 0).sum())
    for col, label in [("inc_lost", "incumbent loses"), ("right_gained", "right gains")]:
        pbar = df[col].mean()
        mdd = min_detectable_diff(n1, n2, pbar)
        say(f"  outcome '{label:<16s}' base rate {pbar:.3f}  ->  "
            f"minimum detectable difference = {mdd*100:.1f} pp")
    say()
    say("  Anything smaller than this is invisible to the study. A null result")
    say("  therefore means 'no large effect', never 'no effect'.")
    say()

    # ---- 2. Primary analyses -----------------------------------------------
    say("-" * 100)
    say("2. PRIMARY ANALYSES  (pre-specified in PROPOSALS.md Part I)")
    say("-" * 100)
    primary = {}
    for outcome, label, hyp in [
            ("inc_lost", "H_incumbent: incumbent loses vote share", "H_incumbent"),
            ("right_gained", "H_right: right parties gain vote share", "H_right")]:
        r = crosstab(df, "happy_fell", outcome)
        lo, hi = cluster_bootstrap(df, "happy_fell", outcome)[:2]
        primary[hyp] = dict(r, boot_lo=lo, boot_hi=hi, outcome=outcome)
        say(fmt(r, label))
        say(f"{'':<46s} cluster-bootstrap 95% CI for the difference: "
            f"[{lo:+.3f}, {hi:+.3f}]")
        say()

    # ---- 2b. Secondary: the same question without discarding magnitude -----
    say("-" * 100)
    say("2b. SECONDARY ANALYSIS (NOT pre-specified --- exploratory)")
    say("    The primary test asks only 'did the incumbent lose?'. That throws away")
    say("    how much. Here the outcome is the change in vote share in percentage")
    say("    points: a two-sample z-test on means (S7 CLT, S11.2, S13).")
    say("-" * 100)
    cont_rows = []
    for col, label in [("d_inc", "incumbent parties"),
                       ("d_right", "right parties (family)"),
                       ("d_right_lr", "right parties (left-right score)")]:
        a = df[df.happy_fell == 1][col]
        b = df[df.happy_fell == 0][col]
        se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        z = (a.mean() - b.mean()) / se
        p = 2 * (1 - Phi(abs(z)))
        lo, hi = cluster_bootstrap_mean(df, "happy_fell", col)
        say(f"  {label:<34s} fell: {a.mean():+6.2f} pp   rose: {b.mean():+6.2f} pp   "
            f"diff: {a.mean()-b.mean():+6.2f} pp   z={z:+.2f}  p={p:.3f}")
        say(f"  {'':<34s} cluster-bootstrap 95% CI for the difference: "
            f"[{lo:+.2f}, {hi:+.2f}] pp")
        cont_rows.append({"outcome": label, "mean_if_fell": a.mean(),
                          "mean_if_rose": b.mean(), "difference": a.mean() - b.mean(),
                          "z": z, "p_value": p, "boot_lo": lo, "boot_hi": hi})
    pd.DataFrame(cont_rows).to_csv(TABLES / "continuous_outcomes.csv", index=False)
    say()
    say("  Note the contrast with 2. above: dichotomising the outcome cost most of")
    say("  the signal on the incumbent question. That is a power result, not a")
    say("  substantive one, and it is why this analysis is reported alongside rather")
    say("  than instead of the pre-specified one.")
    say()

    # ---- 3. The decisive cross-tab -----------------------------------------
    say("-" * 100)
    say("3. THE DECISIVE CROSS-TAB  (is 'the right gains' just 'the incumbent loses'?)")
    say("-" * 100)
    say("  If unhappiness genuinely helps the right, the effect should appear whether")
    say("  or not the outgoing government was itself right-wing. If it appears only")
    say("  when the incumbent was left-wing, then it is the incumbent effect wearing")
    say("  a costume.")
    say()
    strat_rows = []
    known = df[df["inc_is_right"].notna()]
    for val, label in [(0, "outgoing government was LEFT of centre"),
                       (1, "outgoing government was RIGHT of centre")]:
        sub = known[known["inc_is_right"] == val]
        r = crosstab(sub, "happy_fell", "right_gained")
        say(fmt(r, f"  right gains | {label}"))
        strat_rows.append(dict(stratum=label, **r))
        # And the mirror: does the incumbent still lose in this stratum?
        r2 = crosstab(sub, "happy_fell", "inc_lost")
        say(fmt(r2, f"  incumbent loses | {label}"))
        strat_rows.append(dict(stratum=label + " [incumbent outcome]", **r2))
        say()
    pd.DataFrame(strat_rows).to_csv(TABLES / "stratified_by_incumbent_ideology.csv",
                                    index=False)

    # ---- 4. Bayes ----------------------------------------------------------
    say("-" * 100)
    say("4. THE BAYES INVERSION  (S8) --- how diagnostic is an election result?")
    say("-" * 100)
    prior = df["happy_fell"].mean()
    for outcome, label in [("inc_lost", "the incumbent lost vote share"),
                           ("right_gained", "the right gained vote share")]:
        # P(fell | outcome) = P(outcome | fell) P(fell) / P(outcome)
        p_out_given_fell = df[df.happy_fell == 1][outcome].mean()
        p_out_given_rose = df[df.happy_fell == 0][outcome].mean()
        evidence = p_out_given_fell * prior + p_out_given_rose * (1 - prior)
        post = p_out_given_fell * prior / evidence if evidence > 0 else float("nan")
        say(f"  prior P(happiness fell)                      = {prior:.3f}")
        say(f"  posterior P(happiness fell | {label:<28s}) = {post:.3f}")
        say(f"  -> the evidence moves belief by {(post-prior)*100:+.1f} pp; "
            f"likelihood ratio = {p_out_given_fell/p_out_given_rose:.2f}")
        say()

    # ---- 5. The forking grid ----------------------------------------------
    say("-" * 100)
    say("5. THE GARDEN OF FORKING PATHS  (S17) --- every defensible analysis at once")
    say("-" * 100)
    windows = [(1, 2), (1, 3), (1, 4)]
    thresholds = [0.0, 1.0, 2.0]
    outcomes = [("inc_lost", "incumbent loses"),
                ("right_gained", "right gains (family)"),
                ("right_lr_gained", "right gains (left-right score)")]
    samples = [("all", df), ("incumbent parties all contested again",
                             df[df.inc_clean == 1])]

    grid = []
    for near, far in windows:
        for thr in thresholds:
            for oc, oc_label in outcomes:
                for s_label, s_df in samples:
                    d = s_df.copy()
                    delta = d[f"happy_t{near}"] - d[f"happy_t{far}"]
                    d = d[delta.notna()]
                    delta = delta[delta.notna()]
                    d = d.assign(_exp=(delta < -thr).astype(int))
                    r = crosstab(d, "_exp", oc)
                    if not math.isnan(r["p"]):
                        grid.append({
                            "window": f"t-{near} vs t-{far}", "threshold_pp": thr,
                            "outcome": oc_label, "sample": s_label,
                            "n_exposed": r["n1"], "n_unexposed": r["n2"],
                            "p_exposed": r["p1"], "p_unexposed": r["p2"],
                            "diff": r["diff"], "z": r["z"], "p_value": r["p"]})

    g = pd.DataFrame(grid).sort_values("p_value").reset_index(drop=True)
    pv = list(g["p_value"])
    bonf_reject, bonf_alpha = bonferroni(pv)
    g["sig_uncorrected"] = [p < 0.05 for p in pv]
    g["sig_bonferroni"] = bonf_reject
    g["sig_bh"] = benjamini_hochberg(pv)
    g.to_csv(TABLES / "forking_grid.csv", index=False)

    m = len(g)
    say(f"  {m} defensible analyses were run: {len(windows)} comparison windows x "
        f"{len(thresholds)} thresholds x {len(outcomes)} outcomes x {len(samples)} samples.")
    say(f"  significant at p<0.05, uncorrected : {int(g['sig_uncorrected'].sum())}")
    say(f"  survive Bonferroni (alpha={bonf_alpha:.5f})   : {int(g['sig_bonferroni'].sum())}")
    say(f"  survive Benjamini-Hochberg          : {int(g['sig_bh'].sum())}")
    say(f"  expected false positives if nothing were real: {0.05*m:.1f}")
    say()
    say("  Five smallest p-values in the grid:")
    say(f"  {'window':<14s}{'thr':>5s}  {'outcome':<32s}{'sample':<38s}"
        f"{'diff':>8s}{'p':>8s}")
    for _, row in g.head(5).iterrows():
        say(f"  {row['window']:<14s}{row['threshold_pp']:>5.0f}  {row['outcome']:<32s}"
            f"{row['sample'][:36]:<38s}{row['diff']:>+8.3f}{row['p_value']:>8.3f}")
    say()

    # ---- 6. Save primary table --------------------------------------------
    pd.DataFrame([
        {"hypothesis": k, "outcome": v["outcome"],
         "p_if_happiness_fell": v["p1"], "n_fell": v["n1"],
         "p_if_happiness_rose": v["p2"], "n_rose": v["n2"],
         "difference": v["diff"], "z": v["z"], "p_value": v["p"],
         "boot_ci_lo": v["boot_lo"], "boot_ci_hi": v["boot_hi"]}
        for k, v in primary.items()
    ]).to_csv(TABLES / "primary_results.csv", index=False)

    (ROOT / "outputs" / "analysis_log.txt").write_text("\n".join(lines) + "\n")
    say(f"[ok] tables written to {TABLES}")


if __name__ == "__main__":
    main()
