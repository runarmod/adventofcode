import itertools
import sys
import time

import networkx
from aoc_utils_runarmod import get_data

FOUR = ((1, 0), (-1, 0), (0, -1), (0, 1))


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = get_data(2026, 9, test=test).strip("\n").split("\n")

        self.DIRS = {
            "|": ((0, -1), (0, 1)),
            "-": ((-1, 0), (1, 0)),
            "F": ((1, 0), (0, 1)),
            "7": ((-1, 0), (0, 1)),
            "L": ((1, 0), (0, -1)),
            "J": ((-1, 0), (0, -1)),
        }

    def neighbor(self, grid, x, y, d):
        nx, ny = x + d[0], y + d[1]
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
            return grid[ny][nx]
        return "#"

    def points_in(self, grid, x, y, d):
        n = self.neighbor(grid, x, y, d)
        return n in self.DIRS and (-d[0], -d[1]) in self.DIRS[n]

    def blocked(self, grid, x, y, d):
        n = self.neighbor(grid, x, y, d)
        return n == "#" or (n in self.DIRS and (-d[0], -d[1]) not in self.DIRS[n])

    def insert_trace(self, grid):
        at_least_one_changed = False
        for y, line in enumerate(grid):
            for x, c in enumerate(line):
                if c != ".":
                    continue
                for p in "|LJ7F-":
                    opens = self.DIRS[p]
                    if all(self.points_in(grid, x, y, d) for d in opens) or all(
                        self.blocked(grid, x, y, d) for d in FOUR if d not in opens
                    ):
                        grid[y][x] = p
                        at_least_one_changed = True
                        break
        return at_least_one_changed

    def print_time(self, grid):
        times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        s = 0
        for y, line in enumerate(grid):
            for x, c in enumerate(line):
                if c in ".#":
                    continue
                s += times[c] * (1000 * x + y + 1)
        return s

    def is_safe(self, grid, x, y, value):
        return all(
            not self.blocked(grid, x, y, d)
            if d in self.DIRS[value]
            else not self.points_in(grid, x, y, d)
            for d in FOUR
        )

    def closes_small_loop(self, grid, x, y):
        if any(grid[y + dy][x + dx] == "." for dx, dy in self.DIRS[grid[y][x]]):
            # If one of the sides open to ".", no loop is closed
            return False

        start_coords = x, y
        (dx, dy), _ = self.DIRS[grid[y][x]]
        nx, ny = x + dx, y + dy
        loop_length = 1
        while (nx, ny) != start_coords:
            nc = grid[ny][nx]
            if nc == ".":
                # Loop isn't closed
                return False
            d1, d2 = self.DIRS[nc]

            tx, ty = nx + d1[0], ny + d1[1]
            if (tx, ty) == (x, y):
                # Walked the wrong direction
                tx, ty = nx + d2[0], ny + d2[1]

            x, y, nx, ny = nx, ny, tx, ty
            loop_length += 1

        return loop_length < self.total

    def grid_insert_until(self, grid, placements, v):
        if v == len(placements):
            return True

        x, y = placements[v]

        for c in "|-F7JL":
            if self.is_safe(grid, x, y, c):
                grid[y][x] = c

                if not self.closes_small_loop(grid, x, y) and self.grid_insert_until(
                    grid, placements, v + 1
                ):
                    return True

        grid[y][x] = "."
        return False

    def part1(self):
        data = [list(line) for line in self.data]
        while self.insert_trace(data):
            pass

        return self.print_time(data)

    def part2(self):
        data = [list(line) for line in self.data]
        while self.insert_trace(data):
            pass

        self.total = sum(c != "#" for line in data for c in line)

        # Sort empty based on (connected component it is a part of, location). Inserts/changes made
        # are more likely to mess up the routing within a component than globally. The only way a
        # change in one component might make a placement in a completely different component
        # impossible, is if there are shorter non-global cycles that are made. Deadends in each
        # component shows up faster.
        components = networkx.connected_components(networkx_from_grid(data, {"."}))
        empty = [
            p
            for c in sorted(components, key=lambda c: min((y, x) for x, y in c))
            for p in sorted(c, key=lambda p: (p[1], p[0]))
        ]

        sys.setrecursionlimit(10000000)
        assert self.grid_insert_until(data, empty, 0)

        return self.print_time(data)


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(
        f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 1853455 else 'wrong :('}"
    )
    print(
        f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 2663193 else 'wrong :('}"
    )

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


def neighbors4_inside(point: tuple[int, ...], ranges: tuple[range, ...], jump=1):
    for i in range(len(point)):
        for diff in (-jump, jump):
            if point[i] + diff in ranges[i]:
                yield point[:i] + (point[i] + diff,) + point[i + 1 :]


def networkx_from_grid[T](
    grid: list[list[T]], passable_chars: set[T]
) -> networkx.Graph:
    G = networkx.Graph()
    w, h = len(grid[0]), len(grid)

    for x, y in itertools.product(range(w), range(h)):
        if grid[y][x] not in passable_chars:
            continue
        G.add_node((x, y))
        for nx, ny in neighbors4_inside((x, y), (range(w), range(h))):
            if grid[ny][nx] not in passable_chars:
                continue
            G.add_edge((x, y), (nx, ny))
    return G


if __name__ == "__main__":
    main()
