# https://adventofcode.com/2026/day/1

from collections import Counter
from heapq import nsmallest
from math import prod
from operator import itemgetter

sample = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def solve1(input):
    """
    >>> solve1(sample)
    186276
    """
    c = Counter(int(s) for s in input.splitlines())
    return prod(k for k, _ in c.most_common(3))


def solve2(input):
    """
    >>> solve2(sample)
    193050
    """
    c = Counter(int(s) for s in input.splitlines())
    return prod(k for k, _ in nsmallest(3, c.items(), key=itemgetter(1)))
