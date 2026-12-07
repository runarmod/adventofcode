import re
import time
from functools import cache

import z3
from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.data = get_data(2026, 7, test=test).strip("\n").split("\n")

    def part1(self):
        return self.run("SHOVEL")

    def part2(self):
        return self.run("X")

    def run(self, wanted: str):
        @cache
        def pos(name):
            return z3.Real(f"x_{name}"), z3.Real(f"y_{name}")

        solver = z3.Solver()

        for line in self.data:
            if m := re.match(r"(\w+) is at (\d+),(\d+)", line):
                name, x, y = m.group(1), int(m.group(2)), int(m.group(3))
                px, py = pos(name)
                solver.add(x == px, y == py)
            elif m := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
                a, dx, dy, b = m.groups()
                (x1, y1), (x2, y2) = pos(a), pos(b)
                solver.add(x1 == x2 + int(dx), y1 == y2 + int(dy))
            elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
                (x1, y1), (x2, y2), (x3, y3) = map(pos, m.groups(3))
                solver.add(2 * x1 == x2 + x3, 2 * y1 == y2 + y3)

        assert solver.check() == z3.sat
        m = solver.model()
        x, y = pos(wanted)
        return f"{m[x]},{m[y]}"


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    print(
        f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == '10185,13797' else 'wrong :('}"
    )

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
