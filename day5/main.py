import re
from pathlib import Path

def press(button: str, n: int) -> int:
    if button == "oct":
        return int(oct(n)[2:])
    if button == "bksp":
        return n // 10
    if button.startswith("*"):
        return n * int(button[1:])
    if button.startswith("/"):
        return n // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(n).replace(a, b) or 0)
    if n == 0:
        return int(button)
    return int(str(n) + button)


def reachable(text: str, presses: int) -> set[int]:
    buttons = re.findall(r"\[([^\]]+)\]", text)
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(b, n) for n in frontier for b in buttons}
        seen |= frontier
    return seen


def solve_part1(text: str) -> int:
    return sum(reachable(text, 3))


def solve_part2(text: str) -> int:
    buttons = re.findall(r"\[([^\]]+)\]", text)
    seen = {0}
    stack = [0]
    while stack:
        n = stack.pop()
        for b in buttons:
            m = press(b, n)
            if m <= 9999 and m not in seen:
                seen.add(m)
                stack.append(m)
    return sum(seen)


if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
