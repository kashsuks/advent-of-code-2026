from pathlib import Path

def min_solve(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        slots = [None] * k
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            j = i % k
            if slots[j] is None:
                slots[j] = c
            elif slots[j] != c:
                break
        else:
            return k
    return len(barcode)

def solve_part1(text: str) -> int:
    return sum(min_solve(line) for line in text.split())
def solve_part2(text: str) -> int:
    return min_solve("".join(text.split()))

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))


def part_1_bruteforce_helper(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        if all(len({c for c in barcode[i::k] if c != "?"}) <= 1 for i in range(k)):
            return k
    return len(barcode)
