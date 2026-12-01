from collections import Counter
from math import prod
from pathlib import Path

def solve(text: str) -> int:
    ids = [int(line) for line in text.split()]
    top3 = Counter(ids).most_common(3)
    return prod(id_ for id_, _ in top3)

def solve2(text: str) -> int:
    counts = Counter(int(line) for line in text.split())
    least = sorted(counts.items(), key=lambda pair: pair[1])[:3]
    return prod(id_ for id_, _ in least)

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve(text))
    print("Part 2:", solve2(text))
