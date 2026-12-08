def solve(data):
    from collections import defaultdict
    from math import sqrt

    def bfs(start, adjs, stop):
        seen = set()
        seen.add(start)
        q = [(start, 0)]
        while q:
            curr, depth = q.pop(0)
            if stop(curr):
                return depth
            for adj in adjs[curr]:
                if adj in seen:
                    continue
                q.append((adj, depth + 1))
                seen.add(adj)
        return -1

    def get_dist_to(start, target, adjs):
        return bfs(start, adjs, lambda curr: curr == target)
    def get_dist_to_edge(start, adjs):
        return bfs(start, adjs, lambda curr: len(adjs[curr]) < 4)

    # Returns all possible coordinates of a target node based on the distances from the target node to the
    # nodes that we have the coordinates of in the 'coords' dictionary.
    def get_possible_coords(target, coords, adjs):
        possible_coords = set()
        for node in coords:
            current_possible_coordss = set()
            dist = get_dist_to(node, target, adjs)
            for dr in range(dist+1):
                dc = dist - dr
                for s1 in -1, 1:
                    for s2 in -1, 1:
                        d = dr*s1 + 1j*dc*s2
                        current_possible_coordss.add(coords[node]+d)
            if len(possible_coords) == 0:
                possible_coords = current_possible_coordss
            else:
                possible_coords &= current_possible_coordss
        return possible_coords

    lines = data.split("\n")
    adjs = defaultdict(set)
    for line in lines:
        line = line.split("-")
        for adj in line[1].split(","):
            adjs[int(line[0])].add(int(adj))
            adjs[int(adj)].add(int(line[0]))

    for node in adjs:
        if get_dist_to_edge(node, adjs) == sqrt(len(adjs)) // 2:
            part1 = node
            break

    corners = set()
    for node in adjs:
        if len(adjs[node]) == 2:
            corners.add(node)
    corner1 = list(corners)[0]
    for corner in corners:
        if get_dist_to(corner, corner1, adjs) == sqrt(len(adjs)) - 1:
            corner2 = corner
            break

    coords = {}
    coords[1] = 47+30j
    coords[2] = 29+59j
    coords[3] = 56+35j
    corner1_coords = get_possible_coords(corner1, coords, adjs)
    corner2_coords = get_possible_coords(corner2, coords, adjs)
    # Find the coordinates of two non-opposite corners by checking which of their possible coordinates
    # have either the same x or y value.
    for c1 in corner1_coords:
        for c2 in corner2_coords:
            if c1.real == c2.real or c1.imag == c2.imag:
                coords[corner1] = c1
                coords[corner2] = c2
                break
    # Once we have the coordinates of two non-opposite corners, we can fix the coordinates of any other node.
    target_coord = list(get_possible_coords(2026, coords, adjs))[0]
    part2 = f"{int(target_coord.real)},{int(target_coord.imag)}"
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day06.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
