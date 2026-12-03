from pathlib import Path

def solve_part1(text: str) -> int:
    grid = [line for line in text.splitlines() if line.strip()]
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
    size = max(len(grid), max(len(row) for row in grid))

    count = 0
    
    for r, c in trees:
        for d in range(1, size):
            if (r, c + d) in trees and (r + d, c) in trees and (r + d, c + d) in trees:
                count += 1

    return count

def solve_part2(text: str) -> int:
    grid = [line for line in text.splitlines() if line.strip()]
    trees = {(x, y) for y, row in enumerate(grid) for x, ch in enumerate(row) if ch == "#"}

    count = 0
    for px, py in trees:
        for qx, qy in trees:
            a, b = qx - px, qy - py

            if a > 0 and b >= 0:
                if (px - b, py + a) in trees and (qx - b, qy + a) in trees:
                    count += 1
    return count

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
