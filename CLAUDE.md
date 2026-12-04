# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Advent of Code 2026, pure-stdlib Python.

It is stupid to use Claude to solve the problems. You are merely for QOL code such as `aoc.py`, and for
answering a specific question when asked — a bug, a slow brute force, a stdlib detail. Do not write or
finish a solution unless explicitly told to.

## Layout

`aoc.py` holds the input loaders and the run harness. Each `day_NN/solution.py` defines `part1(text)` /
`part2(text)` over the raw input string and ends in one `aoc.run(__file__, part1, part2)` call.

Per day: `input.txt` (gitignored), `ex.txt` for the example input, `ex_ans.txt` for its expected answers
one line per part, and `ex2.txt` when part 2 ships a different example. A part with no line in
`ex_ans.txt` is run without being checked, and a part still raising `NotImplementedError` is reported as
unimplemented rather than crashing the run.

`day_XX/` is the template — copy it to the next day and fill in the number.

Day directories are zero-padded and underscored (`day_01`) — a hyphen is not a valid module name and
breaks the run command.

## Running

```
python -m day_01.solution
```

From the repo root, as a module, so `import aoc` resolves. Direct `python day_01/solution.py` only works
in PyCharm, which puts the content root on `PYTHONPATH`.
