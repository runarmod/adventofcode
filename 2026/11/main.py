import time

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = get_data(2026, 11, test=test).strip("\n").split("\n")

    def part1(self):
        acc = 2026
        for line in self.data:
            ls = line.split()
            if "if" in line:
                less = ls[-2] == "<"
                if not (less and acc < int(ls[-1]) or not less and acc > int(ls[-1])):
                    continue
            if "acc +" in line:
                acc += int(ls[4])
            elif "- acc" in line:
                acc = int(ls[2]) - acc
        return acc

    @staticmethod
    def intersect(r1, r2):
        r = range(max(r1.start, r2.start), min(r1.stop, r2.stop))
        return r if r.start < r.stop else None

    @staticmethod
    def merge(rs):
        out = []
        for r in sorted(rs, key=lambda x: x.start):
            if out and out[-1].stop >= r.start:
                out[-1] = range(out[-1].start, max(out[-1].stop, r.stop))
            else:
                out.append(r)
        return out

    def part2(self):
        ranges = {range(2026, 2027)}
        INF = 10**30
        for line in reversed(self.data):
            ls = line.split()

            def change_val(val, ls=ls, line=line):
                return val - int(ls[4]) if "acc +" in line else int(ls[2]) - val

            def inv_range(r):
                a, b = change_val(r.start), change_val(r.stop - 1)
                return range(min(a, b), max(a, b) + 1)

            if "if" in line:
                k = int(ls[-1])
                if ls[-2] == "<":
                    true_r, false_r = range(-INF, k), range(k, INF)
                else:
                    true_r, false_r = range(k + 1, INF), range(-INF, k + 1)

                new = [self.intersect(inv_range(r), true_r) for r in ranges]
                new += [self.intersect(r, false_r) for r in ranges]
                ranges = self.merge(filter(None, new))
            else:
                ranges = self.merge(inv_range(r) for r in ranges)

        return sum(r.stop - r.start for r in ranges)


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 3545 else 'wrong :('}")
    print(f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 40 else 'wrong :('}")

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
