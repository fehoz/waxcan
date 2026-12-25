#!/usr/bin/env python3
"""waxcan: grams of wax for candle jars."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: jar_ml, jars."""
    return round(a*0.86*b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: waxcan.py jar_ml jars")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "grams")
