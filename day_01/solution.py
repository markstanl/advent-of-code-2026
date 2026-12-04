"""advent of code 2026, day 1. https://adventofcode.com/2026/day/1"""

import aoc
from collections import Counter
import heapq


def part1(text: str) -> int:
    count = Counter(aoc.ints(text))

    ans = 1
    for a, _ in count.most_common(3):
        ans *= a

    return ans


def part2(text: str) -> int:
    count = Counter(aoc.ints(text))

    heap = []
    for a, b in count.items():
        heapq.heappush(heap, (b, a))

    ans = 1
    for i in range(3):
        ans *= heapq.heappop(heap)[1]

    return ans


if __name__ == "__main__":
    aoc.run(__file__, part1, part2)
