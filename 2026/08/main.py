import math
import time

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.seed, self.start, self.length = (
            get_data(2026, 8, test=test).strip("\n").split("\n")
        )
        self.seed = self.seed.split()[-1]
        self.start = int(self.start.split()[-1])
        self.length = int(self.length.split()[-1])

    def part1(self):
        n = 1
        s = self.seed
        while len(s) < self.start + self.length:
            s += s[n - 1 : n * 2 - 1][::-1]
            n += 1
        return s[self.start - 1 : self.start + self.length - 1]

    def part2(self):
        s0 = len(self.seed)

        def char_at(i: int) -> str:
            while i >= s0:
                n = (1 + math.isqrt(1 + 8 * (i - s0))) // 2  # n(n-1)/2 <= (i-s0)
                end = s0 + n * (n + 1) // 2
                i = (n - 1) + (end - 1 - i)
            return self.seed[i]

        start = 100000000000000 + self.start - 1
        return "".join(map(char_at, range(start, start + self.length)))


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(
        f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 'dceacbed' else 'wrong :('}"
    )
    print(
        f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 'edebcaac' else 'wrong :('}"
    )

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
