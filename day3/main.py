from pathlib import Path

def solve_part1(text: str) -> int:
    pass

def solve_part2(text: str) -> int:
    pass

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
