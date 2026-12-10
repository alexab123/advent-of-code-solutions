def solve(data):
    from heapq import heappush, heappop
    from collections import deque
    regions = data.split("\n\n")
    regions = [region.split("\n") for region in regions]

    def parse_region(region):
        robots = set()
        paths = set()
        shelters = set()
        for r in range(len(region)):
            for c in range(len(region[0])):
                e = region[r][c]
                if e == "@":
                    robots.add((r,c))
                    paths.add((r,c))
                elif e == ".":
                    paths.add((r,c))
                elif e == "S":
                    shelters.add((r,c))
                    paths.add((r,c))

        return robots, paths, shelters

    def get_dist_to_shelter(pos, paths, shelters):
        q = deque([(pos, 0)])
        seen = set(pos)
        while q:
            curr, depth = q.popleft()
            if curr in shelters:
                return depth
            r,c = curr
            for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
                adj = (r+dr, c+dc)
                if adj in seen:
                    continue
                if adj in paths or adj in shelters:
                    q.append((adj, depth+1))
                    seen.add(adj)
        return -1

    def get_adjs_broadcast(robots, paths):
        adjs = []
        for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
            adj = []
            for r,c in robots:
                a = (r+dr, c+dc)
                if a not in paths:
                    adj.append((r,c))
                else:
                    adj.append(a)
            adjs.append((tuple(adj)))
        return tuple(adjs)

    def h(robots, dists):
        return max(dists[robot] for robot in robots)

    def total_distance_broadcast(robots, paths, shelters):
        dists = {}
        for path in paths:
            dists[path] = get_dist_to_shelter(path, paths, shelters)
        start = tuple(robots)
        seen = {start}
        g_score = {start: 0}
        f_score = {start: h(robots, dists)}
        q = [(f_score[start], 0, start)]
        i = 1
        while q:
            _, _, robots = heappop(q)
            seen.add(robots)
            i += 1
            if all(robot in shelters for robot in robots):
                return g_score[robots]
            for adj in get_adjs_broadcast(robots, paths):
                tentative_g = g_score[robots] + 1
                if tentative_g < g_score.get(adj, float('inf')):
                    g_score[adj] = tentative_g
                    f_score[adj] = tentative_g + h(robots, dists)
                    heappush(q, (f_score[adj], i, adj))
        return 0

    part1 = part2 = 1
    for region in regions:
        robots, paths, shelters = parse_region(region)
        part1 *= sum(get_dist_to_shelter(robot, paths, shelters) for robot in robots)
        part2 *= total_distance_broadcast(robots, paths, shelters)
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day10.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
