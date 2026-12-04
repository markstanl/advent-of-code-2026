"""input loading and the example-checking run harness used by every day_NN/solution.py.

each day holds input.txt, ex.txt, and ex_ans.txt with one expected example answer per line.
"""

import re
from pathlib import Path
from time import perf_counter
from typing import Any, Callable

Part = Callable[[str], Any]


def lines(text: str) -> list[str]:
    """splits into lines, preserving internal blank lines."""
    return text.splitlines()


def blocks(text: str) -> list[str]:
    """splits on blank lines into paragraph blocks."""
    return text.split("\n\n")


def ints(text: str) -> list[int]:
    """extracts every signed integer, ignoring all other characters."""
    return [int(match) for match in re.findall(r"-?\d+", text)]


def _read(day: Path, name: str) -> str:
    path = day / name
    if not path.exists():
        raise FileNotFoundError(f"missing {path}")
    return path.read_text().rstrip("\n")


def _example(day: Path, part: int) -> str:
    # part 2 occasionally ships its own example
    if part == 2 and (day / "ex2.txt").exists():
        return _read(day, "ex2.txt")
    return _read(day, "ex.txt")


def _expected(day: Path, part: int) -> str:
    """reads part's expected example answer from ex_ans.txt, one line per part."""
    path = day / "ex_ans.txt"
    if not path.exists():
        return ""
    answers = path.read_text().splitlines()
    return answers[part - 1].strip() if part <= len(answers) else ""


def run(source: str, part1: Part, part2: Part | None = None) -> None:
    """checks each part against its example answer, then prints puzzle answers with timing.

    Args:
        source: the calling solution's __file__, used to locate the day's input files.
        part1: solves part 1 from the raw input text.
        part2: solves part 2, once it exists.
    """
    day = Path(source).resolve().parent
    for number, part in enumerate((part1, part2), start=1):
        if part is None:
            continue
        try:
            expected = _expected(day, number)
            if expected:
                example = _example(day, number)
                if not example:
                    raise ValueError(
                        f"part {number} has an answer in ex_ans.txt but the example input is empty"
                    )
                got = part(example)
                assert str(got) == expected, f"part {number} example: expected {expected}, got {got}"
            start = perf_counter()
            answer = part(_read(day, "input.txt"))
        except NotImplementedError:
            print(f"part {number}: not implemented")
            continue
        print(f"part {number}: {answer}  ({(perf_counter() - start) * 1e3:.1f} ms)")
