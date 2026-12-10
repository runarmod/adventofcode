import heapq
import itertools
import time

import networkx
from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.maps = get_data(2026, 10, test=test).strip("\n").split("\n\n")

    def part1(self):
        ss = 1
        for m in self.maps:
            s = 0
            data = m.split("\n")
            G = networkx_from_grid(data, set(".S@"))
            subgraphs = networkx.connected_components(G)
            for sb in subgraphs:
                start, end = (
                    next(c for c in sb if G.nodes[c[0], c[1]]["name"] == "@"),
                    next(c for c in sb if G.nodes[c[0], c[1]]["name"] == "S"),
                )
                s += networkx.shortest_path_length(G, start, end)
            ss *= s
        return ss

    def shortest(
        self, grid, G, starts: list[tuple[int, int]], ends: list[tuple[int, int]]
    ):
        dist = [networkx.single_source_shortest_path_length(G, e) for e in ends]

        def h(ss):
            return max(d[s] for s, d in zip(ss, dist))

        q = [(h(starts), 0, starts)]
        best = {starts: 0}

        while q:
            _, steps, starts = heapq.heappop(q)
            if steps > best[starts]:
                continue
            if starts == ends:
                return steps

            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                new_starts = []
                moved = 0
                for x, y in starts:
                    nx, ny = x + dx, y + dy
                    if grid[y][x] == "S" or grid[ny][nx] == "#":
                        new_starts.append((x, y))
                    else:
                        new_starts.append((nx, ny))
                        moved += 1

                new_starts = tuple(new_starts)
                if moved == 0 or best.get(new_starts, 1 << 30) <= steps + 1:
                    continue  # No point in not moving or moving to where we have been (better)

                best[new_starts] = steps + 1
                heapq.heappush(q, (steps + 1 + h(new_starts), steps + 1, new_starts))
        assert False

    def part2(self):
        ss = 1
        for m in self.maps:
            data = m.split("\n")
            from_to = []
            G = networkx_from_grid(data, set(".S@"))
            subgraphs = networkx.connected_components(G)
            for sb in subgraphs:
                start, end = (
                    next(c for c in sb if G.nodes[c[0], c[1]]["name"] == "@"),
                    next(c for c in sb if G.nodes[c[0], c[1]]["name"] == "S"),
                )
                from_to.append((start, end))
            ss *= self.shortest(data, G, *zip(*from_to))
        return ss


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == None else 'wrong :('}")
    print(f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == None else 'wrong :('}")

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
        for nx, ny in neighbors4_inside((x, y), (range(w), range(h))):
            if grid[ny][nx] not in passable_chars:
                continue
            G.add_node((x, y), name=grid[y][x])
            G.add_node((nx, ny), name=grid[ny][nx])
            G.add_edge((x, y), (nx, ny))
    return G


if __name__ == "__main__":
    main()
