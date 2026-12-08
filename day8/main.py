from pathlib import Path
from math import isqrt
import re

def parse(text: str) -> tuple[str, int, int]:
    seed = re.search(r"Seed:\s*([A-Za-z]+)", text)[1]
    start = int(re.search(r"start:\s*(\d+)", text)[1])
    length = int(re.search(r"length:\s*(\d+)", text)[1])
    return seed, start, length

def char_at(seed: str, p: int) -> str:
    # p is 0-indexed. After step k the string has L0 + k(k+1)/2 letters, so we
    # never build it: just walk p back to the letter it was copied from.
    # Step n appends seed positions n-1 .. 2n-2 reversed, so offset j in that
    # block came from 2n-2-j. p ~ n^2/2 shrinks to ~2n each hop -> O(log log p).
    L0 = len(seed)
    while p >= L0:
        q = p - L0
        m = (isqrt(8 * q + 1) - 1) // 2  # last full step: m(m+1)/2 <= q
        n, j = m + 1, q - m * (m + 1) // 2
        p = 2 * n - 2 - j
    return seed[p]

def solve_part1(text: str) -> str:
    seed, start, length = parse(text)
    return "".join(char_at(seed, p) for p in range(start - 1, start - 1 + length))

def solve_part2(text: str) -> str:
    seed, start, length = parse(text)
    start += 100_000_000_000_000
    return "".join(char_at(seed, p) for p in range(start - 1, start - 1 + length))

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
