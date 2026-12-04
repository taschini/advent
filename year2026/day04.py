# https://adventofcode.com/2026/day/4


sample1 = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

sample2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


def find_min_period(s: str) -> int:
    """Return the minimum period of s achievable by replacing '?' wildcards.

    A string has period k if it is a prefix of a k-character pattern repeated
    one or more times, allowing a partial final repetition.

    >>> [find_min_period(s) for s in sample1.splitlines()]
    [3, 2, 5, 4, 1, 1]

    >>> find_min_period("".join(sample2.splitlines()))
    16
    """
    for k in range(1, len(s) + 1):
        # k is a period if s[r], s[r + k], s[r + 2 * k], ... are all the same character or '?'.
        if all(len(set(s[r::k]) - {"?"}) <= 1 for r in range(k)):
            return k


def solve1(input):
    """
    >>> solve1(sample1)
    16
    """
    return sum(find_min_period(s) for s in input.splitlines())


def solve2(input):
    """
    >>> solve2(sample2)
    16
    """
    return find_min_period("".join(input.splitlines()))
