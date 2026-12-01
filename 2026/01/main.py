import functools
import time
from collections import Counter

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = tuple(
            map(int, get_data(2026, 1, test=test).strip("\n").split("\n"))
        )

    def part1(self):
        m = Counter(self.data).most_common(3)
        return functools.reduce(lambda s, x: s * x[0], m, 1)

    def part2(self):
        m = Counter(self.data).most_common()[-3:]
        return functools.reduce(lambda s, x: s * x[0], m, 1)


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(
        f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 186276 else 'wrong :('}"
    )
    print(
        f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 193050 else 'wrong :('}"
    )

    solution = Solution()
    part1 = solution.part1()
    part2 = solution.part2()
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
