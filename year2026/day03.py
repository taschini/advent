# https://adventofcode.com/2026/day/3

import pytest


def solve1(input):
    trees = {
        (i, j)
        for i, s in enumerate(input.splitlines())
        for j, c in enumerate(s)
        if c == "#"
    }

    return sum(
        1
        for i, j in trees
        for p, q in trees
        if q == j
        and (di := p - i) > 0
        and (i, j + di) in trees
        and (p, q + di) in trees
    )


samples1 = [
    (1, "#...#\n.....\n.....\n.....\n#...#\n"),
    (1, ".#..#\n.....\n.....\n.#..#\n.....\n"),
    (1, ".....\n.....\n.##..\n.##..\n.....\n"),
    (1, "#.###\n.##.#\n##.##\n.#.#.\n.##.#\n"),
    (2, "#..#\n.##.\n.##.\n#..#\n"),
    (2, "#...#\n.....\n..#.#\n.....\n#.#.#\n"),
    (2, "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#\n"),
    (2, ".##..\n.##.#\n.....\n#.##.\n..##.\n"),
    (5, "#.#.#\n.....\n#.#.#\n.....\n#.#.#\n"),
    (30, "#####\n#####\n#####\n#####\n#####\n"),
]


@pytest.mark.parametrize("expected, input", samples1)
def test_solve_1(expected, input):
    assert expected == solve1(input)


def solve2(input):
    trees = {
        (i, j)
        for i, s in enumerate(input.splitlines())
        for j, c in enumerate(s)
        if c == "#"
    }

    return sum(
        1
        for i, j in trees
        for p, q in trees
        if (di := p - i) > 0
        and (dj := q - j) >= 0
        and (i - dj, j + di) in trees
        and (p - dj, q + di) in trees
    )


samples2 = [
    (1, "#...#\n.....\n.....\n.....\n#...#\n"),
    (1, ".#...\n....#\n.....\n#....\n...#.\n"),
    (1, "..#..\n.....\n#...#\n.....\n..#..\n"),
    (1, "....#..\n.......\n#......\n.......\n......#\n.......\n..#....\n"),
    (5, "#.###\n.##.#\n##.##\n.#.#.\n.##.#\n"),
    (6, "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#\n"),
    (6, "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..\n"),
    (196, "#######\n#######\n#######\n#######\n#######\n#######\n#######\n"),
]


@pytest.mark.parametrize("expected, input", samples2)
def test_solve_2(expected, input):
    assert expected == solve2(input)
