"""Usage: python3 scripts/funnel.py 500000 0 50000 0.5 0.25 0.1"""
from fractions import Fraction
from math import ceil
import sys

def funnel(target, actual, value, *rates):
    if target < 0 or actual < 0 or value <= 0 or any(not 0 < r <= 1 for r in rates):
        raise ValueError("Gebruik positiewe opbrengs en koerse groter as 0 tot 1.")
    counts = [ceil(max(Fraction(0), target-actual)/value)]
    for rate in rates:
        counts.append(ceil(counts[-1]/rate))
    return counts

if __name__ == "__main__":
    try:
        print(*funnel(*map(Fraction, sys.argv[1:])))
    except (ValueError, ZeroDivisionError, TypeError) as error:
        sys.exit(f"{error}\n{__doc__}")
