#!/usr/bin/env python3
"""Check the residual bound for a same-sample mean and Bessel sample SD.

This is a feasibility check, not an outlier test. Assumes n >= 2 and s > 0.
"""

import argparse
import json
import math
from fractions import Fraction


def check_feasibility(n, multiplier="3"):
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError("n must be an integer >= 2; sample SD is otherwise undefined")
    try:
        k = Fraction(str(multiplier))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("multiplier must be a finite positive number") from exc
    if k <= 0:
        raise ValueError("multiplier must be positive")
    # Exact comparison with a strict |residual| > k*s criterion.
    possible = Fraction((n - 1) ** 2, n) > k * k
    return {
        "n": n,
        "multiplier": str(multiplier),
        "assumptions": "same-sample mean, Bessel sample SD, s > 0",
        "max_residual_over_s_bound": (n - 1) / math.sqrt(n),
        "strict_threshold_exceedance_possible": possible,
        "interpretation": (
            "Exceedance is mathematically possible; detection power is not assessed."
            if possible else
            "No point can exceed this threshold; passing it cannot exclude anomalies."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="number of observations, >= 2")
    parser.add_argument("--multiplier", default="3", help="strict threshold multiple, default 3")
    args = parser.parse_args()
    try:
        result = check_feasibility(args.n, args.multiplier)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
