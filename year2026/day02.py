# https://adventofcode.com/2026/day/2


def solve1(input, pattern="roygbv"):
    """
    >>> solve1("obbvb")
    16
    >>> solve1("roygbv")
    11
    >>> solve1("vbgyor")
    30
    >>> solve1("vvvvvv")
    35
    """
    current = 0
    n = len(pattern)
    for k in [pattern.index(c) for c in input]:
        offset = n if k <= current % n else 0
        current = current // n * n + offset + k
    return current


def solve2(input, pattern="roygbv"):
    """
    >>> solve2("rybryb")
    32
    >>> solve2("vrvbvg")
    33
    >>> solve2("groovyyoyo")
    55
    >>> solve2("roygbvroygbvroygbv")
    103
    """
    r = pattern[1:] + pattern[0]
    return (len(input) - 1) * len(r) + min(r.index(c) for c in input) + 1
