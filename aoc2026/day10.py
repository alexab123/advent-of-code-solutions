def solve(data):
    from math import prod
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

    def solve_region(region):
        robots, paths, shelters, _ = parse_region(region)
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
                if dc == -1 and (r,c) == (1,14):
                    print(a in paths)
                if a not in paths and a not in shelters: # if this robot cant move in this direction then dont move it
                    adj.append((r,c))
                else: # if it can move then move it
                    adj.append(a)
            adjs.append((tuple(adj), dirs[(dr,dc)]))
        return tuple(adjs)

    # distance to end can be just the part1 solve function
    def solve_region_broadcast(region): # states are tuples of robot positions, edges are directions that move all robots at once. dijkstras to get to the shelter
        robots, paths, shelters, crystals = parse_region(region)
        start = tuple(robots)
        q = [(start, 0, [])]
        seen = {start: ""}
        c = 0
        while q:
            #print(len(q))
            robots, depth, path = q.pop(0)
            # if "".join(path) == "RRRRDLLL":
            #     print("".join(path), c)
            #     print(depth)
            #     vis(robots, paths, shelters, crystals, region)
            if all(robot in shelters for robot in robots):
                return depth

            for adj, dir in get_adjs_broadcast(robots, paths, shelters):


                if adj in seen:
                    continue
                seen[adj] = "".join(path + [dir])
                q.append(((adj, depth + 1, path.copy() + [dir])))
        return 0
    part1 = prod(solve_region(region) for region in regions)
    part2 = prod(solve_region_broadcast(region) for region in regions)
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day10.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
