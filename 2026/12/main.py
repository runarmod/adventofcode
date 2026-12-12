import functools
import heapq
import itertools
import time

import networkx
from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        rooms = [
            section.split("\n\n")
            for section in get_data(2026, 12, test=test).strip("\n").split("\n\n\n")
        ]
        self.maps = {sec[0][-3]: [s.split("\n") for s in sec[1:]] for sec in rooms}

    def part1(self):
        side_len = len(self.maps["T"][0])
        dir_midpoints = {
            "UP": (side_len // 2, 0),
            "DOWN": (side_len // 2, side_len - 1),
            "RIGHT": (side_len - 1, side_len // 2),
            "LEFT": (0, side_len // 2),
        }
        deltas = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}
        opposite = {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}

        @functools.cache
        def distance(remaining_rec_steps: int, name: str, f: str, t: str):
            recursive, mundane = self.maps[name]
            if remaining_rec_steps == 0:
                loc_1, loc_2 = dir_midpoints[f], dir_midpoints[t]
                try:
                    return networkx.shortest_path_length(
                        networkx_from_grid(mundane, {"."}), loc_1, loc_2
                    )
                except networkx.NetworkXNoPath:
                    return float("inf")

            end = dir_midpoints[t]
            q = [(0, dir_midpoints[f], f)]
            seen = set()
            while q:
                d, pos, side = heapq.heappop(q)
                if side == "END":
                    return d
                if (pos, side) in seen:
                    continue
                seen.add((pos, side))

                x, y = pos
                for out, (dx, dy) in deltas.items():
                    if side == out:
                        continue  # Do not go out same direction as in
                    cost = d + distance(
                        remaining_rec_steps - 1, recursive[y][x], side, out
                    )
                    if cost == float("inf"):
                        continue
                    if (
                        pos == end and out == t
                    ):  # We go to the final position with correct out-direction
                        heapq.heappush(q, (cost, pos, "END"))

                    nx, ny = x + dx, y + dy
                    if not (nx in range(side_len) and ny in range(side_len)):
                        continue  # Outside grid
                    heapq.heappush(q, (1 + cost, (nx, ny), opposite[out]))
            return float("inf")

        assert (
            not self.test or distance(1, "T", "LEFT", "RIGHT") == 40
        )  # Example in example
        return distance(
            1 + 8, "T", "LEFT", "RIGHT"
        )  # 1 + 8 = "Start with a recursive ... perform a total of eight recursive expansions"


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    print(
        f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 19472200 else 'wrong :('}"
    )

    solution = Solution()
    print(f"Part 1: {solution.part1()}")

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
