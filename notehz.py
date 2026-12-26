#!/usr/bin/env python3
"""notehz: frequency of a note a number of semitones from A."""
import sys


def calc(semitones, a4_hz):
    """notehz takes semitones, a4_hz."""
    return round(a4_hz*2**(semitones/12), 2)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: notehz.py semitones a4_hz")
    notehz_in = [float(x) for x in sys.argv[1:]]
    print(calc(*notehz_in), "hertz")
