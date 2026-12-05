import time
from collections import deque

from aoc_utils_runarmod import get_data


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.data = (
            get_data(2026, 5, test=test)
            .strip("\n")
            .replace("]", "")
            .replace("[", "")
            .split(" ")
        )

    def generate_next_states(self, state):
        possible_states = set()
        for possible in self.data:
            match possible.partition("->"):
                case ("oct", "", ""):
                    possible_states.add(oct(int(state))[2:])
                case ("bksp", "", ""):
                    possible_states.add("0" if len(state) == 1 else state[:-1])
                case (a, "->", b):
                    possible_states.add(state.replace(a, b))
                case (n, "", "") if n.isdigit():
                    possible_states.add(state + n)
                case (n, "", "") if n[0] == "*":
                    possible_states.add(str(int(state) * int(n[1:])))
                case (n, "", "") if n[0] == "/":
                    possible_states.add(str(int(state) // int(n[1:])))
        return possible_states

    def solve(self, part2=False):
        seen = set()  # part 1: (presses, state), part 2: state
        q = deque([(0, "0")])
        while q:
            presses, state = q.popleft()
            if len(state) > 1 and state[0] == "0":
                state = state[1:]
            if part2 and len(state) > 4:
                continue
            if not part2 and presses > 3:
                break

            key = state if part2 else (presses, state)
            if key in seen:
                continue
            seen.add(key)

            q.extend((presses + 1, s) for s in self.generate_next_states(state))

        if part2:
            return sum(int(v) for v in seen)
        return sum(int(v) for s, v in seen if s == 3)

    def part1(self):
        return self.solve()

    def part2(self):
        return self.solve(part2=True)


def main():
    start = time.perf_counter()

    test = Solution(test=True)
    test1 = test.part1()
    test2 = test.part2()
    print(f"(TEST) Part 1: {test1}, \t{'correct :)' if test1 == 4268 else 'wrong :('}")
    print(
        f"(TEST) Part 2: {test2}, \t{'correct :)' if test2 == 35332647 else 'wrong :('}"
    )

    solution = Solution()
    print(f"Part 1: {solution.part1()}")
    print(f"Part 2: {solution.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


if __name__ == "__main__":
    main()
