# https://adventofcode.com/2026/day/5

sample = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


def solve1(input):
    """
    >>> solve1(sample)
    4268
    """
    buttons = [make_button(x) for x in input.strip().split(" ")]

    s = {0}
    for k in range(3):
        s |= {button(x) for button in buttons for x in s}
    return sum(s)


def solve2(input):
    """
    >>> solve2(sample)
    35332647
    """
    buttons = [make_button(x) for x in input.strip().split(" ")]
    s = {0}
    t = {y for button in buttons for x in s if (y := button(x)) <= 9999}
    while t != s:
        s = t
        t = s | {y for button in buttons for x in s if (y := button(x)) <= 9999}
    return sum(s)


def make_button(s):
    from parse import parse

    if s == "[oct]":
        return lambda x: int(oct(x)[2:])
    if s == "[bksp]":
        return lambda x: x // 10
    if p := parse("[{:d}]", s):
        return lambda x: x * 10 + p.fixed[0]
    if p := parse("[*{:d}]", s):
        return lambda x: x * p.fixed[0]
    if p := parse("[/{:d}]", s):
        return lambda x: x // p.fixed[0]
    if p := parse("[{:d}->{:d}]", s):
        return lambda x: int(str(x).replace(str(p.fixed[0]), str(p.fixed[1])))
    raise ValueError(f"Unrecognized button: {s}")


def test_make_button():
    assert make_button("[3]")(0) == 3
    assert make_button("[3]")(3) == 33

    assert make_button("[*11]")(0) == 0
    assert make_button("[*11]")(123) == 1353

    assert make_button("[/7]")(118) == 16
    assert make_button("[/7]")(16) == 2

    assert make_button("[1->8]")(101) == 808
    assert make_button("[0->8]")(0) == 8

    assert make_button("[oct]")(123) == 173
    assert make_button("[oct]")(173) == 255

    assert make_button("[bksp]")(26) == 2
    assert make_button("[bksp]")(2) == 0
    assert make_button("[bksp]")(0) == 0
