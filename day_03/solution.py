"""advent of code 2026, day XX. https://adventofcode.com/2026/day/XX"""

import aoc


def part1(text: str) -> int:
    lines = aoc.lines(text)

    num_squares = 0
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] != "#":
                continue
            # only want the hashtags

            for k in range(j+1, len(lines[i])):
                if lines[i][k] != "#":
                    continue
                # check if there exists a hashtag in the rest of the line
                # in which case, we check if a square is made in any of the next
                # lines
                if i + (k-j) > len(lines) - 1:
                    continue
                if lines[i + (k-j)][j] == "#" and lines[i + (k-j)][k] == "#":
                    num_squares += 1

    return num_squares



def part2(text: str) -> int:
    """
    we note a couple of things about this problem.
    to ensure no double checking, we will ONLY consider additional
    elements bottom-right of the candidate tile (inclusive on current
    horizontal line, exclusive on vertical line).

    :param text:
    :return:
    """
    lines = aoc.lines(text)

    num_squares = 0

    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] != "#":
                continue

            # consider ALL elements bottom right
            for k in range(i, len(lines)):
                for l in range(j+1, len(lines[i])):
                    if lines[k][l] != "#":
                        continue

                    # we have a candidate value at [k][l] to compare to [i][j[
                    # need to compute where we expect the other values
                    vertical_diff = k - i # line DIFFs
                    horizontal_diff = l - j
                    if i + horizontal_diff > len(lines) - 1 or j - vertical_diff < 0:
                        continue

                    if lines[i+horizontal_diff][j-vertical_diff] != "#":
                        continue

                    if k + horizontal_diff > len(lines) - 1:
                        continue

                    if lines[k+horizontal_diff][l-vertical_diff] == "#":
                        num_squares += 1

    return num_squares





if __name__ == "__main__":
    aoc.run(__file__, part1, part2)
