from pathlib import Path

COLORS = "roygbv"

def solve_part1(text: str) -> int:
    pos = 0
    total = 0
    for ch in text.strip():
        if ch not in COLORS:
            continue
        dist = (COLORS.index(ch) - pos) % 6 or 6
        total += dist
        pos = COLORS.index(ch)
    return total

def solve_part2(text: str) -> int:
    counts = [0] * 6
    for ch in text.strip():
        if ch in COLORS:
            counts[COLORS.index(ch)] += 1
    pos = 0  # start at red
    total = 0
    for _ in range(sum(counts)):
        best = max(
            (i for i in range(6) if counts[i]),
            key=lambda i: (i - pos) % 6 or 6,
        )
        total += (best - pos) % 6 or 6
        counts[best] -= 1
        pos = best
    return total

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
