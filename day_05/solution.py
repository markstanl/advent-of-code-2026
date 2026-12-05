"""advent of code 2026, day 05. https://adventofcode.com/2026/day/05"""

import aoc
from itertools import permutations

def is_integer(s):
    try:
        int(s)
        return True
    except ValueError:
        return False


def part1(text: str) -> int:
    inputs = [button[1:-1] for button in text.split(' ')]
    inputs = [*inputs, *inputs, *inputs]
    final_vals = set()
    for i in range(4):
        for perm in permutations(inputs, i):
            val = 0
            for press in perm:
                if is_integer(press):
                    val = f'{val}{press}'
                elif press[0] == '*':
                    val = val * int(press[1:])
                elif press[0] == '/':
                    val = val // int(press[1:])
                elif '->' in press:
                    before, after = press.split('->')
                    val = str(val)
                    val = val.replace(before, after)
                elif 'oct' in press:
                    val = format(val, 'o')
                elif 'bksp' in press:
                    val = str(val)
                    val = val[:-1]
                    if val == '':
                        val = 0
                val = int(val)
            final_vals.add(val)

    return sum(val for val in final_vals)


def part2(text: str) -> int:
    buttons = [button[1:-1] for button in text.split(' ')]
    final_vals = set()

    seen = {0}
    stack = [0]
    while stack:
        val = stack.pop()
        for button in buttons:
            new_val = press(val, button)
            if new_val in seen or len(str(new_val)) > 4:
                continue
            seen.add(new_val)
            stack.append(new_val)

    return sum(val for val in seen)


def press(val: int, press: str):
    if is_integer(press):
        val = f'{val}{press}'
    elif press[0] == '*':
        val = val * int(press[1:])
    elif press[0] == '/':
        val = val // int(press[1:])
    elif '->' in press:
        before, after = press.split('->')
        val = str(val)
        val = val.replace(before, after)
    elif 'oct' in press:
        val = format(val, 'o')
    elif 'bksp' in press:
        val = str(val)
        val = val[:-1]
        if val == '':
            val = 0
    val = int(val)
    return val



if __name__ == "__main__":
    aoc.run(__file__, part1, part2)
