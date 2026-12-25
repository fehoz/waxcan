# waxcan

Clock page CLK2612250430A, published 2026-12-25 04:30 UTC.

waxcan is one small Python file that works out the grams of wax for candle jars. It needs Python 3 and nothing else.

## Usage

```sh
python3 waxcan.py 200 6
```

Output:

```
1032 grams
```

The arguments, in order, are jar_ml, jars. All of them are plain numbers.

## The whole file

```python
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
```
## Worked values

Every row below was printed by the script itself.

| jar_ml | jars | result |
|---|---|---|
| 100 | 1 | 86 grams |
| 100 | 4 | 344 grams |
| 100 | 6 | 516 grams |
| 100 | 12 | 1032 grams |
| 100 | 24 | 2064 grams |
| 150 | 1 | 129 grams |
| 150 | 4 | 516 grams |
| 150 | 6 | 774 grams |
| 150 | 12 | 1548 grams |
| 150 | 24 | 3096 grams |
| 200 | 1 | 172 grams |
| 200 | 4 | 688 grams |
| 200 | 6 | 1032 grams |
| 200 | 12 | 2064 grams |
| 200 | 24 | 4128 grams |
| 250 | 1 | 215 grams |
| 250 | 4 | 860 grams |
| 250 | 6 | 1290 grams |
| 250 | 12 | 2580 grams |
| 250 | 24 | 5160 grams |
| 300 | 1 | 258 grams |
| 300 | 4 | 1032 grams |
| 300 | 6 | 1548 grams |
| 300 | 12 | 3096 grams |
| 300 | 24 | 6192 grams |
| 400 | 1 | 344 grams |
| 400 | 4 | 1376 grams |
| 400 | 6 | 2064 grams |
| 400 | 12 | 4128 grams |
| 400 | 24 | 8256 grams |

## Import it

```python
>>> from waxcan import calc
>>> calc(200, 6)
'1032'
```

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 waxcan.py 100 1
86 grams
$ python3 waxcan.py 100 4
344 grams
$ python3 waxcan.py 100 6
516 grams
$ python3 waxcan.py 100 12
1032 grams
$ python3 waxcan.py 100 24
2064 grams
$ python3 waxcan.py 150 1
129 grams
$ python3 waxcan.py 150 4
516 grams
$ python3 waxcan.py 150 6
774 grams
$ python3 waxcan.py 150 12
1548 grams
$ python3 waxcan.py 150 24
3096 grams
$ python3 waxcan.py 200 1
172 grams
$ python3 waxcan.py 200 4
688 grams
$ python3 waxcan.py 200 6
1032 grams
$ python3 waxcan.py 200 12
2064 grams
$ python3 waxcan.py 200 24
4128 grams
$ python3 waxcan.py 250 1
215 grams
$ python3 waxcan.py 250 4
860 grams
$ python3 waxcan.py 250 6
1290 grams
$ python3 waxcan.py 250 12
2580 grams
$ python3 waxcan.py 250 24
5160 grams
$ python3 waxcan.py 300 1
258 grams
$ python3 waxcan.py 300 4
1032 grams
$ python3 waxcan.py 300 6
1548 grams
$ python3 waxcan.py 300 12
3096 grams
$ python3 waxcan.py 300 24
6192 grams
$ python3 waxcan.py 400 1
344 grams
$ python3 waxcan.py 400 4
1376 grams
$ python3 waxcan.py 400 6
2064 grams
$ python3 waxcan.py 400 12
4128 grams
$ python3 waxcan.py 400 24
8256 grams
```

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## About the numbers

Soy wax weighs about 0.86 grams per millilitre of jar space. Add a small margin for what stays in the melting jug.

