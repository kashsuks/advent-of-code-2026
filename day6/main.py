from collections import defaultdict, deque
from fractions import Fraction
from math import isqrt
from pathlib import Path

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

def parse(text: str) -> dict[str, set[str]]:
    graph = defaultdict(set)
    for line in text.strip().splitlines():
        light, rest = line.split("-")
        for other in rest.split(","):
            a, b = light.strip(), other.strip()
            graph[a].add(b)
            graph[b].add(a)
    return graph

def bfs(graph: dict[str, set[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    q = deque([start])
    while q:
        n = q.popleft()
        for m in graph[n]:
            if m not in dist:
                dist[m] = dist[n] + 1
                q.append(m)
    return dist

def solve_part1(text: str) -> int:
    graph = parse(text)
    if len(graph) == 1:
        return int(next(iter(graph)))

    corners = [n for n in graph if len(graph[n]) == 2]
    dists = [bfs(graph, c) for c in corners]

    for n in graph:
        if len({d[n] for d in dists}) == 1:
            return int(n)
    raise ValueError("no single middle light")

def grid_positions(graph: dict[str, set[str]]) -> dict[str, tuple[int, int]]:
    n = isqrt(len(graph))
    if n == 1:
        return {next(iter(graph)): (0, 0)}
    corners = [x for x in graph if len(graph[x]) == 2]
    a = corners[0]
    da = bfs(graph, a)
    
    # corner on the same edge
    b = next(c for c in corners[1:] if da[c] == n - 1)
    db = bfs(graph, b)

    pos = {}
    for x in graph:
        col = (da[x] - db[x] + n - 1) // 2
        pos[x] = (col, da[x] - col)
    return pos

def solve_part2(text: str, anchors=ANCHORS, target: str = "2026") -> str:
    pos = grid_positions(parse(text))
    t1 = anchors["1"]

    def rel(k):
        return (pos[k][0] - pos["1"][0], pos[k][1] - pos["1"][1])

    (c2, r2), (c3, r3) = rel("2"), rel("3")
    d2 = (anchors["2"][0] - t1[0], anchors["2"][1] - t1[1])
    d3 = (anchors["3"][0] - t1[0], anchors["3"][1] - t1[1])

    # every light sits at t1 + col·u + row·v; solve for u and v using lights 2 and 3
    det = c2 * r3 - c3 * r2
    u = [Fraction(r3 * d2[i] - r2 * d3[i], det) for i in (0, 1)]
    v = [Fraction(c2 * d3[i] - c3 * d2[i], det) for i in (0, 1)]

    c, r = rel(target)
    return f"{t1[0] + c * u[0] + r * v[0]},{t1[1] + c * u[1] + r * v[1]}"

if __name__ == "__main__":
    text = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", solve_part1(text))
    print("Part 2:", solve_part2(text))
