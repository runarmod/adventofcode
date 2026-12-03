import time

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = get_data(2026, 3, test=test).strip("\n").split("\n")

    def part1(self):
        count = 0
        for y, line in enumerate(self.data):
            for x, c in enumerate(line):
                if c != "#":
                    continue
                for nx in range(x + 1, len(line)):
                    dx = nx - x
                    if (
                        self.data[y][x + dx] == "#"
                        and y + dx < len(self.data)
                        and self.data[y + dx][x] == "#"
                        and self.data[y + dx][x + dx] == "#"
                    ):
                        count += 1
        return count

    def part2(self):
        count = 0
        for y, line in enumerate(self.data):
            for x, c in enumerate(line):
                if c != "#":
                    continue
                for nx in range(x + 1, len(line)):
                    for ny in range(y, len(self.data)):
                        dx = nx - x
                        dy = ny - y
                        if (
                            self.data[y + dy][x + dx] == "#"
                            and y + dx < len(self.data)
                            and 0 <= x - dy < len(line)
                            and self.data[y + dx][x - dy] == "#"
                            and 0 <= y + dx + dy < len(self.data)
                            and 0 <= x + dx - dy < len(line)
                            and self.data[y + dx + dy][x + dx - dy] == "#"
                        ):
                            count += 1
        return count


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 91 else 'wrong :('}")
    print(f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 196 else 'wrong :('}")

    solution = Solution()
    part1 = solution.part1()
    part2 = solution.part2()
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
