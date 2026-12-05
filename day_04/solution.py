"""advent of code 2026, day 04. https://adventofcode.com/2026/day/04"""

import aoc

colors = "roygbv"

def part1(text: str) -> int:
    total = 0
    lines = aoc.lines(text)

    for line in lines:
        n = len(line)
        for i in range(1, n+1):
            candidate_solution = [None]*i
            invalid = False
            for j in range(n):
                if line[j] == candidate_solution[j % i] or line[j] == "?":
                    continue
                else:
                    if not candidate_solution[j % i]:
                        candidate_solution[j % i] = line[j]
                    else:
                        invalid = True
                        break
            if not invalid:
                total += i
                break

    return total



def part2(text: str) -> int:
    return part1(''.join(aoc.lines(text)))


if __name__ == "__main__":
    aoc.run(__file__, part1, part2)
