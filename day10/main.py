from pathlib import Path
from collections import deque
from functools import cache
from math import prod
import heapq

INF = 1 << 60

def parse(block):
    rows = block.splitlines()
    w = max(map(len, rows)) + 2
    grid = ["#" * w] + ["#" + r.ljust(w - 2, "#") + "#" for r in rows] + ["#" * w]
    flat = "".join(grid)
    moves = [[c + o if flat[c] != "#" != flat[c + o] else c for c in range(len(flat))]
             for o in (-w, -1, w, 1)]
    find = lambda ch: [i for i, x in enumerate(flat) if x == ch]
    return moves, find("@"), find("S")

def bfs(moves, sources):
    dist = [INF] * len(moves[0])
    for s in sources:
        dist[s] = 0
    q = deque(sources)
    while q:
        c = q.popleft()
        for mv in moves:
            if dist[mv[c]] == INF:
                dist[mv[c]] = dist[c] + 1
                q.append(mv[c])
    return dist

def region_cost(block):
    moves, robots, shelters = parse(block)
    cost = [[bfs(moves, [r])[s] for s in shelters] for r in robots]

    @cache  # robot i picks a shelter not in used bitmask
    def best(i, used):
        if i == len(robots):
            return 0
        return min((cost[i][j] + best(i + 1, used | 1 << j)
                    for j in range(len(shelters)) if not used >> j & 1), default=INF)
    return best(0, 0)

def broadcast_cost(block):
    moves, robots, shelters = parse(block)
    goal, h = set(shelters), bfs(moves, shelters)

    def step(state, mv, d):
        occ = set(state)
        # leaders go first so a line of robots moves together
        for p in (state[::-1] if d >= 2 else state):
            if mv[p] not in occ:
                occ.remove(p)
                occ.add(mv[p])
        return tuple(sorted(occ))

    start = tuple(sorted(robots))
    seen, heap = {start: 0}, [(0, 0, start)]
    while heap:
        _, g, state = heapq.heappop(heap)
        if g > seen[state]:
            continue
        if goal.issuperset(state):
            return g
        for d, mv in enumerate(moves):
            nxt = step(state, mv, d)
            if g + 1 < seen.get(nxt, INF):
                seen[nxt] = g + 1
                heapq.heappush(heap, (g + 1 + max(h[p] for p in nxt), g + 1, nxt))
    raise ValueError("no broadcast sequence works")

def solve_part1(text):
    return prod(map(region_cost, text.strip().split("\n\n")))

def solve_part2(text):
    return prod(map(broadcast_cost, text.strip().split("\n\n")))

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
