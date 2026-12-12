def solve(data):
    from heapq import heappush, heappop
    from functools import cache

    def get_entances(size):
        m = size//2
        return {"l": (m, 0), "r": (m, size-1), "t": (0, m), "b": (size-1, m)}

    def get_mundane_adjs(curr, nodes):
        r,c = curr
        for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
            adj = (r+dr, c+dc)
            if adj in nodes:
                yield adj, 1
    @cache
    def get_mundane_dists(room):
        layout = rooms[room][0]
        size = len(layout)
        nodes = {(r,c) for r in range(size) for c in range(size) if layout[r][c] == "." }
        return get_entrance_dists(get_entances(size), lambda curr: get_mundane_adjs(curr, nodes))

    def dijkstra(start, get_adjs):
        dists = {start: 0}
        visited = set()
        counter = 0
        q = [(0, counter, start)]
        while q:
            _, _, curr = heappop(q)
            if curr in visited:
                continue
            visited.add(curr)
            for adj, adj_dist in get_adjs(curr):
                dist = dists[curr] + adj_dist
                if dist < dists.get(adj, float("inf")):
                    dists[adj] = dist
                    counter += 1
                    heappush(q, (dists[adj], counter, adj))
        return dists

    def get_recursive_adjs(curr, prev_dists):
        (r,c), dir = curr
        for adj_dir, dist in prev_dists[(r,c)][dir].items():
            yield ((r,c), adj_dir), dist
        dr,dc = dirs[dir]
        ar,ac = (r+dr, c+dc)
        if (ar,ac) in prev_dists:
            yield ((ar, ac), opposites[dir]), 1

    def get_entrance_dists(entrances, get_adjs):
        result = {}
        for name, start in entrances.items():
            dists = dijkstra(start, get_adjs)
            result[name] = {other: dists[end] for other, end in entrances.items() if other != name and end in dists}
        return result

    @cache
    def get_recursive_dists(room, expansions_left):
        if expansions_left == 0:
            return get_mundane_dists(room)
        layout = rooms[room][1]
        size = len(layout)
        dists = {}
        for r in range(size):
            for c in range(size):
                dists[(r,c)] = get_recursive_dists(layout[r][c], expansions_left-1)
        entrances = {name: (pos, name) for name, pos in get_entances(size).items()}
        return get_entrance_dists(entrances, lambda curr: get_recursive_adjs(curr, dists))

    opposites = {"l":"r", "r":"l", "t":"b", "b":"t"}
    dirs = {"l":(0,-1), "r":(0,1), "t":(-1,0), "b":(1,0)}

    data = data.split("\n\n\n")
    data = [room.split("\n\n") for room in data]
    rooms = {}
    for i in range(len(data)):
        rooms[data[i][0][-3]] = (data[i][2].split("\n"), data[i][1].split("\n"))

    part1 = get_recursive_dists("T", 1 + 8)["l"]["r"]
    part2 = "[Deliver the Supplies]"

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day12.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
