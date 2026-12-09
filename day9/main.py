from pathlib import Path
import sys

sys.setrecursionlimit(100000)

SHAPES = {
    "|": (1, 1, 0, 0),
    "-": (0, 0, 1, 1),
    "F": (0, 1, 0, 1),
    "7": (0, 1, 1, 0),
    "L": (1, 0, 0, 1),
    "J": (1, 0, 1, 0),
}

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
SIDES_TO_SHAPE = {v: k for k, v in SHAPES.items()}
UP, DOWN, LEFT, RIGHT = range(4)

DIRS = [(-1, 0, UP, DOWN), (1, 0, DOWN, UP), (0, -1, LEFT, RIGHT), (0, 1, RIGHT, LEFT)]

def solve(grid):
    # every one of the trace tiles starts with the possible shapes
    # '.' = all six
    cand = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == ".":
                cand[r, c] = set(SHAPES)
            elif ch in SHAPES:
                cand[r, c] = {ch}

    # prune shapes for edges no neighbour shape agrees with
    changed = True
    while changed:
        changed = False
        for (r, c), opts in cand.items():
            keep = set()
            for s in opts:
                ok = True
                for dr, dc, mine, theirs in DIRS:
                    want = SHAPES[s][mine]
                    nb = cand.get((r + dr, c + dc))
                    if nb is None:
                        if want:
                            ok = False
                            break
                    elif not any(SHAPES[t][theirs] == want for t in nb):
                        ok = False
                        break
                if ok:
                    keep.add(s)
            if keep != opts:
                cand[r, c] = keep
                changed = True
    return cand

def solve_part1(text: str) -> int:
    grid = [l for l in text.splitlines() if l]
    return sum(
        COST[next(iter(o))] * (1 + r + 1000 * c)
        for (r, c), o in solve(grid).items()
        if len(o) == 1
    )

def solve_part2(text: str) -> int:
    grid = [l for l in text.splitlines() if l]
    idx = {}
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] != "#":
                idx[r, c] = len(idx)
    
    n = len(idx)

    eu, ev = [], []
    inc = [[] for _ in range(n)]
    edge_at = {}
    for (r, c), u in idx.items():
        for dr, dc, mine, theirs in DIRS[1::2]:
            v = idx.get((r + dr, c + dc))
            if v is not None:
                e = len(eu)
                eu.append(u); ev.append(v)
                inc[u].append((e, mine)); inc[v].append((e, theirs))
                edge_at[min(u, v), max(u, v)] = e

    state = [-1] * len(eu) # -1 unknown, 0 off, 1 on
    end = list(range(n)) # other end of the path a tile sits on
    on_count = [0]

    def set_edge(st, en, cnt, e, val, queue):
        if st[e] != -1:
            return st[e] == val
        st[e] = val
        a, b = eu[e], ev[e]
        if val == 1:
            ea, eb = en[a], en[b]
            cnt[0] += 1
            if ea == b:  
                # closes a loop
                # only OK if it covers the whole board
                if cnt[0] != n:
                    return False
            else:
                en[ea], en[eb] = eb, ea
                # joining the two path ends early would make a sub-loop
                k = edge_at.get((min(ea, eb), max(ea, eb)))
                if k is not None and st[k] == -1 and cnt[0] + 1 < n:
                    st[k] = 0
                    queue.append(ea); queue.append(eb)
        queue.append(a); queue.append(b)
        return True

    def propagate(st, en, cnt, queue):
        while queue:
            # each tile needs exactly 2 connections
            v = queue.pop()
            on = unk = 0
            for e, _ in inc[v]:
                if st[e] == 1: on += 1
                elif st[e] == -1: unk += 1
            if on > 2 or on + unk < 2:
                return False
            if unk and (on == 2 or on + unk == 2):
                val = 0 if on == 2 else 1
                for e, _ in inc[v]:
                    if st[e] == -1 and not set_edge(st, en, cnt, e, val, queue):
                        return False
        return True

    # undamaged tiles fix their four sides
    queue = list(range(n))
    for (r, c), u in idx.items():
        ch = grid[r][c]
        if ch in SHAPES:
            want = SHAPES[ch]
            sides = {s for _, s in inc[u]}
            if any(want[s] and s not in sides for s in range(4)):
                raise ValueError(f"tile at {(r, c)} points off the board")
            for e, s in inc[u]:
                if not set_edge(state, end, on_count, e, want[s], queue):
                    raise ValueError("contradiction in fixed tiles")
    if not propagate(state, end, on_count, queue):
        raise ValueError("no solution")

    nbrs = [[(e, eu[e] ^ ev[e] ^ v) for e, _ in inc[v]] for v in range(n)]

    def connected(st):
        # every tile must still be reachable through edges not ruled out
        seen = [False] * n
        seen[0] = True
        stack, cnt = [0], 1
        while stack:
            v = stack.pop()
            for e, u in nbrs[v]:
                if st[e] and not seen[u]:
                    seen[u] = True
                    cnt += 1
                    stack.append(u)
        return cnt == n

    def search(st, en, cnt):
        if not connected(st):
            return None
        # branch on the tile with the fewest open choices, preferring path ends
        best, best_score = None, 9
        for v in range(n):
            on = unk = 0
            for e, _ in inc[v]:
                if st[e] == 1: on += 1
                elif st[e] == -1: unk += 1
            if unk:
                score = unk - (on == 1)
                if score < best_score:
                    best, best_score = v, score
                    if score <= 1:
                        break
        if best is None:
            return st if cnt[0] == n else None
        e = next(e for e, _ in inc[best] if st[e] == -1)
        for val in (1, 0):
            s2, e2, c2 = st[:], en[:], cnt[:]
            q = []
            if set_edge(s2, e2, c2, e, val, q) and propagate(s2, e2, c2, q):
                res = search(s2, e2, c2)
                if res is not None:
                    return res
        return None

    final = search(state, end, on_count)
    if final is None:
        raise ValueError("no single loop exists")

    total = 0
    for (r, c), u in idx.items():
        sides = [0, 0, 0, 0]
        for e, s in inc[u]:
            if final[e] == 1:
                sides[s] = 1
        total += COST[SIDES_TO_SHAPE[tuple(sides)]] * (1 + r + 1000 * c)
    return total

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
