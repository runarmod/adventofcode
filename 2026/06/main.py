import itertools
import re
import time

import networkx
import z3
from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.G = networkx.Graph()
        for line in get_data(2026, 6, test=test).strip().split("\n"):
            src, *dsts = map(int, re.findall(r"\d+", line))
            for dst in dsts:
                self.G.add_edge(src, dst)

    def part1(self):
        G = self.G.copy()
        while len(G) > 1:
            edge_nodes = tuple(node for node, degree in G.degree if degree != 4)
            G.remove_nodes_from(edge_nodes)
        return next(iter(G.nodes))

    def part2(self):
        target = 2026 if not self.test else 7
        known_coords = (
            {1: (47, 30), 2: (29, 59), 3: (56, 35)}
            if not self.test
            else {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        )
        corners = (n for n, d in self.G.degree if d == 2)
        all_coords = {
            n: (z3.Int(f"x{n}"), z3.Int(f"y{n}")) for n in (target, *corners)
        } | known_coords

        solver = z3.Solver()
        for a, b in itertools.combinations(all_coords, 2):
            d = networkx.shortest_path_length(self.G, a, b)
            solver.add(
                z3.Abs(all_coords[a][0] - all_coords[b][0])
                + z3.Abs(all_coords[a][1] - all_coords[b][1])
                == d
            )

        solver.check()
        m = solver.model()
        x, y = all_coords[target]
        return f"{m[x]},{m[y]}"


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 6 else 'wrong :('}")
    print(
        f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == '12,22' else 'wrong :('}"
    )

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
