#!/usr/bin/env python3
"""Sends needed PER VARIANT to tell two reply rates apart (two-proportion test).

Formula (normal approximation, two-sided, unpooled under the alternative; the
standard Fleiss / Lachin form used by most power calculators):

    n = ( z_a * sqrt(2 * pbar * (1 - pbar)) + z_b * sqrt(p1(1-p1) + p2(1-p2)) )^2
        / (p1 - p2)^2,      pbar = (p1 + p2) / 2,
    z_a = z(1 - alpha/2), z_b = z(power)

--continuity applies the Fleiss continuity correction:
    n_cc = n/4 * (1 + sqrt(1 + 4 / (n * |p1 - p2|)))^2

Inputs:
  --p1 0.01            baseline rate (decimal or percent: 1 or 0.01 both mean 1%;
                       values of 1 or more are read as percent, so write 0.5% as 0.005)
  --p2 0.02            rate you hope the variant reaches  (or use --lift)
  --lift 0.5           relative lift instead of --p2 (0.5 = +50%, so 1% -> 1.5%)
  --alpha 0.05         two-sided significance level
  --power 0.8          chance of detecting the difference if it is real
  --continuity         add the continuity correction (more conservative)
  --table              print a ready-made table of common reply-rate comparisons
  --n N                reverse mode: with N sends per variant, smallest p2 you could detect

Examples:
  python3 sample_size.py --p1 1 --p2 2
  python3 sample_size.py --p1 0.02 --lift 0.5 --power 0.9
  python3 sample_size.py --p1 1 --n 500
  python3 sample_size.py --table
"""
import argparse
import math
import sys
from statistics import NormalDist


def rate(x):
    x = float(x)
    if x <= 0:
        raise argparse.ArgumentTypeError("rate must be > 0")
    return x / 100 if x >= 1 else x


def n_per_arm(p1, p2, alpha=0.05, power=0.8, continuity=False):
    if p1 == p2:
        return math.inf
    za = NormalDist().inv_cdf(1 - alpha / 2)
    zb = NormalDist().inv_cdf(power)
    pbar = (p1 + p2) / 2
    num = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    n = num / (p1 - p2) ** 2
    if continuity:
        n = n / 4 * (1 + math.sqrt(1 + 4 / (n * abs(p1 - p2)))) ** 2
    return math.ceil(n)


def min_detectable(p1, n, alpha, power, continuity):
    lo, hi = p1 * 1.000001, 0.999
    if n_per_arm(p1, hi, alpha, power, continuity) > n:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if n_per_arm(p1, mid, alpha, power, continuity) > n:
            lo = mid
        else:
            hi = mid
    return hi


TABLE = [(0.01, 0.015), (0.01, 0.02), (0.01, 0.03), (0.02, 0.03), (0.02, 0.04),
         (0.03, 0.045), (0.03, 0.06), (0.05, 0.075), (0.05, 0.10)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog=__doc__.split("\n", 2)[2],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--p1", type=rate)
    ap.add_argument("--p2", type=rate)
    ap.add_argument("--lift", type=float)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.8)
    ap.add_argument("--continuity", action="store_true")
    ap.add_argument("--n", type=int)
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args(argv)
    if not (0 < a.alpha < 1 and 0 < a.power < 1):
        sys.exit("error: alpha and power must be between 0 and 1")

    note = f"two-sided alpha {a.alpha:g}, power {a.power:.0%}" + (", continuity-corrected" if a.continuity else "")
    if a.table:
        print(f"Sends needed PER VARIANT ({note})")
        print(f"  {'Baseline':>9} {'Variant':>9} {'Per variant':>12} {'Both arms':>10}")
        for p1, p2 in TABLE:
            n = n_per_arm(p1, p2, a.alpha, a.power, a.continuity)
            print(f"  {p1:>9.1%} {p2:>9.1%} {n:>12,} {2 * n:>10,}")
        print("Small senders can only detect big differences: test bold changes, not word swaps.")
        return 0

    if a.p1 is None:
        sys.exit("error: give --p1 (or --table)")
    if a.n:
        p2 = min_detectable(a.p1, a.n, a.alpha, a.power, a.continuity)
        if p2 is None:
            print(f"With {a.n:,} sends per variant no realistic difference from {a.p1:.2%} is detectable ({note}).")
        else:
            print(f"With {a.n:,} sends per variant and a {a.p1:.2%} baseline, the variant must reach about "
                  f"{p2:.2%} ({p2 / a.p1 - 1:+.0%} relative) to be detected ({note}). Smaller real gains will "
                  f"usually look like noise.")
        return 0
    if (a.p2 is None) == (a.lift is None):
        sys.exit("error: give exactly one of --p2 or --lift")
    p2 = a.p2 if a.p2 is not None else a.p1 * (1 + a.lift)
    if not 0 < p2 < 1:
        sys.exit("error: variant rate must be between 0 and 100%")
    n = n_per_arm(a.p1, p2, a.alpha, a.power, a.continuity)
    print(f"{a.p1:.2%} vs {p2:.2%}: {n:,} sends per variant, {2 * n:,} in total ({note}).")
    print(f"At those sends you expect about {a.p1 * n:.0f} vs {p2 * n:.0f} replies.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
