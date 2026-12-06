from math import sqrt


def solve(data):
    from collections import defaultdict
    part1 = part2 = 0
    lines = data.split("\n")
    adjs = defaultdict(set)
    for line in lines:
        line = line.split("-")
        for adj in line[1].split(","):
            adjs[int(line[0])].add(int(adj))
            adjs[int(adj)].add(int(line[0]))
    def dist_to_edge(start, adjs):
        seen = set()
        seen.add(start)
        q = [(start, 0)]
        while q:
            curr, depth = q.pop(0)
            if len(adjs[curr]) < 4:
                return depth
            for adj in adjs[curr]:
                if adj in seen:
                    continue
                q.append((adj, depth + 1))
                seen.add(adj)
    def get_dists(start, adjs):
        seen = set()
        seen.add(start)
        q = [(start, 0)]
        dists = {start: 0}
        while q:
            curr, depth = q.pop(0)
            for adj in adjs[curr]:
                if adj in seen:
                    continue
                q.append((adj, depth + 1))
                dists[adj] = depth + 1
                seen.add(adj)
        return dists
    def get_dist_to(start, target, adjs):
        seen = set()
        seen.add(start)
        q = [(start, 0)]
        while q:
            curr, depth = q.pop(0)
            if curr == target:
                return depth
            for adj in adjs[curr]:
                if adj in seen:
                    continue
                q.append((adj, depth + 1))
                seen.add(adj)
        return -1

    for node in adjs:
        if dist_to_edge(node, adjs) == sqrt(len(adjs)) // 2:
            part1 = node
            break
    coords = {}
    coords[1] = 47+30j
    coords[2] = 29+59j
    coords[3] = 56+35j
    example_coords = {}
    example_coords[1] = 11+20j
    example_coords[2] = 10+22j
    example_coords[3] = 12+20j
    #coords = example_coords
    target = 2026

    def calculate_coords(target, coords, adjs):
        total_possible_coords = set()
        for node in coords:
            possible_coords = set()
            dist = get_dist_to(node, target, adjs)
            for dr in range(dist+1):
                dc = dist - dr
                for s1 in -1, 1:
                    for s2 in -1, 1:
                        d = dr*s1 + 1j*dc*s2
                        possible_coords.add(coords[node]+d)
            if len(total_possible_coords) == 0:
                total_possible_coords = possible_coords
            else:
                total_possible_coords = total_possible_coords.intersection(possible_coords)

        return total_possible_coords

    while target not in coords:
        for node in adjs:
            coord = calculate_coords(node, coords, adjs)
            if len(coord) == 1:
                coords[node] = list(coord)[0]
                #print(calculate_coords(node, coords, adjs))
                #print(node)
            print(len(coords))
    print(coords[target])
    return part1, part2

"""
    total_possible_coords = set()
    for node in (1,2,3):
        possible_coords = set()
        dist = get_dist_to(node, target, adjs)
        print(dist)
        for dr in range(dist+1):
            dc = dist - dr
            for s1 in -1, 1:
                for s2 in -1, 1:
                    d = dr*s1 + 1j*dc*s2
                    possible_coords.add(coords[node]+d)
        print()
        if len(total_possible_coords) == 0:
            total_possible_coords = possible_coords
        else:
            total_possible_coords = total_possible_coords.intersection(possible_coords)

        print(len(total_possible_coords))
        print(total_possible_coords)
"""

    #47,54 wrong

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day06.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
