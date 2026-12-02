import time

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = get_data(2026, 2, test=test).strip("\n")
        self.c = "roygbv"

    def get_distance(self, program):
        i = 0
        for c in program:
            i += 1
            while self.c[i % len(self.c)] != c:
                i += 1
        return i

    def part1(self):
        return self.get_distance(self.data)

    def part2(self):
        return self.get_distance(
            sorted(
                self.data,
                key=lambda x: (self.c[1:] + self.c[:1]).index(x),
                reverse=True,
            )
        )


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 23 else 'wrong :('}")
    print(f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 103 else 'wrong :('}")

    solution = Solution()
    part1 = solution.part1()
    part2 = solution.part2()
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
