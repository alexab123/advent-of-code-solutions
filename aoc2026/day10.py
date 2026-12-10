def solve(data):
    from math import prod
    from heapq import heappush, heappop
    regions = data.split("\n\n")
    regions = [region.split("\n") for region in regions]
    def vis(robots, paths, shelters, crystals, region):
        region = [list("."*len(line)) for line in region]
        for r in range(len(region)):
            for c in range(len(region[0])):
                e = (r,c)
                if e in robots:
                    region[r][c] = "@"
                elif e in paths:
                    region[r][c] = "."
                elif e in shelters:
                    region[r][c] = "S"
                elif e in crystals:
                    region[r][c] = "#"
        for l in region:
            print("".join(l))
        print()
    def parse_region(region):
        robots = set()
        paths = set()
        shelters = set()
        crystals = set()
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
                elif e == "#":
                    crystals.add((r,c))
        return robots, paths, shelters, crystals

    def total_distance(robots, paths, shelters):
        total = 0
        for start in robots:
            q = [(start, 0)]
            seen = {start}
            while q:
                curr, depth = q.pop(0)
                r,c = curr
                if curr in shelters:
                    total += depth
                    break
                for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
                    adj = (r+dr, c+dc)
                    if adj in seen:
                        continue
                    if adj in paths or adj in shelters:
                        q.append((adj, depth+1))
                        seen.add(adj)
        return total
    dirs = {(1,0):"D", (-1,0):"U", (0,1):"R", (0,-1):"L"}
    def get_adjs_broadcast(robots, paths, shelters):
        adjs = []
        for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
            adj = []
            for r,c in robots:
                a = (r+dr, c+dc)
                if a not in paths and a not in shelters: # if this robot cant move in this direction then dont move it
                    adj.append((r,c))
                else: # if it can move then move it
                    adj.append(a)
            adjs.append((tuple(adj), dirs[(dr,dc)]))
        return tuple(adjs)

    # distance to end can be just the part1 solve function
    def total_distance_broadcast(robots, paths, shelters): # states are tuples of robot positions, edges are directions that move all robots at once. dijkstras to get to the shelter
        start = tuple(robots)
        seen = {start}
        g_score = {start: 0}
        f_score = {start: total_distance(start, paths, shelters)}
        q = [(f_score[start], start)]
        while q:
            _, robots = heappop(q)
            if all(robot in shelters for robot in robots):
                print(g_score[robots])
                return g_score[robots]
            seen.add(robots)
            for adj, dir in get_adjs_broadcast(robots, paths, shelters):
                tentative_g = g_score[robots] + 1
                if tentative_g < g_score.get(adj, float('inf')):
                    g_score[adj] = tentative_g
                    f_score[adj] = tentative_g + total_distance(adj, paths, shelters)
                    heappush(q, (f_score[adj], adj))
        return 0
    part1 = part2 = 1
    for region in regions:
        robots, paths, shelters, crystals = parse_region(region)
        part1 *= total_distance(robots, paths, shelters)
        part2 *= total_distance_broadcast(robots, paths, shelters)
    return part1, part2
    # too high 3569087457
    # 32 *

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day10.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
# use a star with part 1 as heuristic (i think its admissible)
