def solve(data):
    lines = [list(line) for line in data.splitlines()]
    damaged_traces = set()
    traces = {}
    obstructions = set()
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            e = lines[r][c]
            if e == ".":
                damaged_traces.add((r,c))
            elif e == "#":
                obstructions.add((r,c))
            else:
                traces[(r,c)] = e
    up = (-1, 0)
    down = (1, 0)
    left = (0, -1)
    right = (0, 1)
    dirs = (up, down, left, right)
    shape_to_dirs = {
        "|": {up, down},
        "-": {left, right},
        "F": {down, right},
        "7": {down, left},
        "L": {up, right},
        "J": {up, left},
    }
    microseconds = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    class UnionFind:
        def __init__(self, items):
            self.parent = {x: x for x in items}
            self.count = len(self.parent)
        def find(self, x):
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]
        def union(self, x, y):
            x, y = self.find(x), self.find(y)
            if x != y:
                self.parent[x] = y
                self.count -= 1
    def print_time(traces):
        return sum(microseconds[trace] * (1 + r + 1000*c) for (r,c), trace in traces.items())
    def get_adjs(pos, directions):
        r, c = pos
        return [(r+dr, c+dc) for dr, dc in directions]
    def build_disjoint_components():
        uf = UnionFind(traces.keys() | damaged_traces)
        for pos, trace in traces.items():
            for adj in get_adjs(pos, shape_to_dirs[trace]):
                uf.union(pos, adj)
        return uf
    def get_damaged_trace_connections(pos):
        required = set()
        available = set()
        r, c = pos
        for dr, dc in dirs:
            adj = (r+dr, c+dc)
            if adj in damaged_traces:
                available.add((dr, dc))
            elif adj in traces and (-dr,-dc) in shape_to_dirs[traces[adj]]: # Adjacent has to be a trace and it has to point into us
                required.add((dr, dc))
                available.add((dr, dc))
        return required, available
    def deduce_damaged_trace(pos, uf):
        required, available = get_damaged_trace_connections(pos)
        candidates = []
        for trace, directions in shape_to_dirs.items():
            if not required.issubset(directions): # For a shape to be valid, it must connect to all the required directions, so required must be a subset of directions
                continue
            if not directions.issubset(available): # For a shape to be valid, it must not connect to directions that are not available, so directions must be a subset of available
                continue
            if uf is not None:
                new_connections = directions - required # Only the directions that connect to damaged traces since we don't want to check directions that go back into the disjoint component we are in
                if creates_small_cycle(pos, new_connections, uf):
                    continue
            candidates.append(trace)
        if len(candidates) == 1: # If we can only place one shape here, then return that shape
            return candidates[0]
        return None # If we can't know for sure what shape should be placed here, return none
    def creates_small_cycle(pos, new_connections, uf):
        # Simulate adding all new connections (connections that don't already exist). If a connection joins
        # vertices that are already connected, either originally or through a previous simulated connection, it creates a cycle.
        # Only allow the cycle if it includes every disjoint component, meaning it's a full cycle (i.e. it connects the entire grid together).
        joined = {uf.find(pos)}
        for adj in get_adjs(pos, new_connections):
            root = uf.find(adj)
            if root in joined and len(joined) != uf.count:
                return True
            joined.add(root)
        return False
    def deduce(uf=None):
        changed = True
        while changed:
            changed = False
            for pos in damaged_traces.copy():
                trace = deduce_damaged_trace(pos, uf)
                if trace is None:
                    continue
                traces[pos] = trace
                damaged_traces.remove(pos)
                changed = True
                if uf is not None:
                    for adj in get_adjs(pos, shape_to_dirs[trace]):
                        uf.union(pos, adj)

    deduce()
    part1 = print_time(traces)

    # Part 2: Deduce using local connections and cycle prevention
    uf = build_disjoint_components()
    deduce(uf)
    part2 = print_time(traces)

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day09.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
