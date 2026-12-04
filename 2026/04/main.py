import itertools
import time

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = get_data(2026, 4, test=test).strip("\n").split("\n")

    def jump_works(self, index, jump, word):
        letter = word[index]
        for i in itertools.chain(
            range(index, len(word), jump), range(index - jump, -1, -jump)
        ):
            if word[i] not in ("?", letter):
                return False
        return True

    def instructions_in_barcode(self, barcode):
        barcode_len = len(barcode)
        possible = None
        for i, c in enumerate(barcode):
            if c == "?":
                continue

            local_possible = set()
            jump_set = range(1, barcode_len + 1) if possible is None else possible
            for jump in jump_set:
                if self.jump_works(i, jump, barcode):
                    local_possible.add(jump)

            possible = (
                possible & local_possible if possible is not None else local_possible
            )

        return 1 if possible is None else min(possible)

    def part1(self):
        count = 0
        for line in self.data:
            count += self.instructions_in_barcode(line)
        return count

    def part2(self):
        return self.instructions_in_barcode("".join(self.data))


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 31 else 'wrong :('}")
    print(f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 16 else 'wrong :('}")

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
