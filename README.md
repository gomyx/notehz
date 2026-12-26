# notehz

Clock page CLK2612260530A, published 2026-12-26 05:30 UTC.

Orchestras do not all agree on where A lives, and early music groups put it far lower.

A pocket calculator for the frequency of a note a number of semitones from A, kept in a single file called `notehz.py`.

## Session transcript

The `notehz` grid again, as commands you can paste.

```console
$ python3 notehz.py -21 415
123.38 hertz
$ python3 notehz.py -21 432
128.43 hertz
$ python3 notehz.py -21 440
130.81 hertz
$ python3 notehz.py -21 442
131.41 hertz
$ python3 notehz.py -21 466
138.54 hertz
$ python3 notehz.py -12 415
207.5 hertz
$ python3 notehz.py -12 432
216.0 hertz
$ python3 notehz.py -12 440
220.0 hertz
$ python3 notehz.py -12 442
221.0 hertz
$ python3 notehz.py -12 466
233.0 hertz
$ python3 notehz.py -9 415
246.76 hertz
$ python3 notehz.py -9 432
256.87 hertz
$ python3 notehz.py -9 440
261.63 hertz
$ python3 notehz.py -9 442
262.81 hertz
$ python3 notehz.py -9 466
277.09 hertz
$ python3 notehz.py -5 415
310.9 hertz
$ python3 notehz.py -5 432
323.63 hertz
$ python3 notehz.py -5 440
329.63 hertz
$ python3 notehz.py -5 442
331.13 hertz
$ python3 notehz.py -5 466
349.11 hertz
$ python3 notehz.py 3 415
493.52 hertz
$ python3 notehz.py 3 432
513.74 hertz
$ python3 notehz.py 3 440
523.25 hertz
$ python3 notehz.py 3 442
525.63 hertz
$ python3 notehz.py 3 466
554.17 hertz
$ python3 notehz.py 12 415
830.0 hertz
$ python3 notehz.py 12 432
864.0 hertz
$ python3 notehz.py 12 440
880.0 hertz
$ python3 notehz.py 12 442
884.0 hertz
$ python3 notehz.py 12 466
932.0 hertz
```

## Examples

A grid of answers produced by running `notehz`.

| semitones | a4_hz | notehz says |
|---|---|---|
| -21 | 415 | 123.38 hertz |
| -21 | 432 | 128.43 hertz |
| -21 | 440 | 130.81 hertz |
| -21 | 442 | 131.41 hertz |
| -21 | 466 | 138.54 hertz |
| -12 | 415 | 207.5 hertz |
| -12 | 432 | 216.0 hertz |
| -12 | 440 | 220.0 hertz |
| -12 | 442 | 221.0 hertz |
| -12 | 466 | 233.0 hertz |
| -9 | 415 | 246.76 hertz |
| -9 | 432 | 256.87 hertz |
| -9 | 440 | 261.63 hertz |
| -9 | 442 | 262.81 hertz |
| -9 | 466 | 277.09 hertz |
| -5 | 415 | 310.9 hertz |
| -5 | 432 | 323.63 hertz |
| -5 | 440 | 329.63 hertz |
| -5 | 442 | 331.13 hertz |
| -5 | 466 | 349.11 hertz |
| 3 | 415 | 493.52 hertz |
| 3 | 432 | 513.74 hertz |
| 3 | 440 | 523.25 hertz |
| 3 | 442 | 525.63 hertz |
| 3 | 466 | 554.17 hertz |
| 12 | 415 | 830.0 hertz |
| 12 | 432 | 864.0 hertz |
| 12 | 440 | 880.0 hertz |
| 12 | 442 | 884.0 hertz |
| 12 | 466 | 932.0 hertz |

## Assumptions

Negative numbers go down from the A above middle C. Pianos are stretch tuned and drift from these values at the extremes.

## The whole file

Nothing is hidden; this is the complete `notehz.py`:

```python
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
```
## Quick start

Try `notehz` with a typical set of inputs:

```sh
python3 notehz.py -5 415
```

The reply from `notehz` is:

```
310.9 hertz
```

Inputs for `notehz` are positional: semitones, a4_hz.

## Behaviour

Expect a single line of output from `notehz`. It touches no files and stays offline. Missing or extra inputs end with a usage message, and non numeric text fails with ValueError.

## As a module

To reuse the sum, import `calc` from `notehz`; no unit text is attached:

```python
>>> from notehz import calc
>>> calc(-5.0, 415.0)
310.9
```

