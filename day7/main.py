import re
from collections import Counter
from fractions import Fraction
from pathlib import Path

# a - t*b
# dropping anything that becomes 0
def sub(a, b, t):
    return {k: v for k in a.keys() | b.keys() if (v := a.get(k, 0) - t * b.get(k, 0))}

def locate(text: str, name: str) -> str:
    owned = {}
    for line in text.strip().splitlines():
        names = re.findall(r"[A-Z]+", line)
        eq = Counter()
        for n in names[1:]:
            eq[n] -= 1
        eq[names[0]] += max(1, len(names) - 1)
        eq["x"], eq["y"] = map(int, re.findall(r"[+-]?\d+", line) or (0, 0))

        # use a gaussian elimination to remove any equations that pre exist 
        for k in [k for k in eq if k in owned]:
            eq = sub(eq, owned[k], eq[k])
        unknowns = [k for k in eq if k.isupper()]

        if not unknowns:
            continue

        p = unknowns[0]
        c = Fraction(eq[p])
        eq = {k: v / c for k, v in eq.items()}
        for k, o in owned.items():
            if p in o:
                owned[k] = sub(o, eq, o[p])
        owned[p] = eq

    # known once the equation has no other names left in it
    o = owned[name]
    assert [k for k in o if k.isupper()] == [name], f"{name} can't be pinned down"
    return f"{o.get('x', 0)},{o.get('y', 0)}"

def solve_part1(text: str) -> str:
    return locate(text, "SHOVEL")

def solve_part2(text: str) -> str:
    return locate(text, "X")

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
