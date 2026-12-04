"""advent of code 2026, day XX. https://adventofcode.com/2026/day/XX"""

import aoc
from collections import Counter

waypoints = 'roygbv'

def part1(text: str) -> int:
    line = aoc.lines(text)[0]

    distance = 0
    waypoint_pointer = 0
    line_pointer = 0
    while line_pointer < len(line):
        waypoint_pointer = (waypoint_pointer + 1) % len(waypoints)
        distance += 1

        if waypoints[waypoint_pointer] == line[line_pointer]:
            line_pointer += 1

    return distance

def part2(text: str) -> int:
    count = Counter(aoc.lines(text)[0])

    current_color_pointer = 0
    word = ''

    while count:
        if waypoints[current_color_pointer] in count:
            word += waypoints[current_color_pointer] * count[waypoints[current_color_pointer]]
            del count[waypoints[current_color_pointer]]

        while waypoints[current_color_pointer] not in count and count:
            current_color_pointer = (current_color_pointer - 1) % len(waypoints)

    return part1(word)



if __name__ == "__main__":
    aoc.run(__file__, part1, part2)
