def solve(data):
    from collections import defaultdict
    from heapq import heappush, heappop
    from functools import cache
    part1 = part2 = 0
    data = data.split("\n\n\n")
    data = [room.split("\n\n") for room in data]
    rooms = {}
    for i in range(len(data)):
        rooms[data[i][0][-3]] = (data[i][2].split("\n"), data[i][1].split("\n"))

    def get_mundane_adjs(curr, nodes):
        r,c = curr
        for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
            adj = (r+dr, c+dc)
            if adj not in nodes:
                continue
            yield adj, 1
    @cache
    def get_mundane_dists(room): # dists from edges to other edges
        nodes = set()
        mundane_layout = rooms[room][0] # Gets the mundane layout for this room
        size = len(mundane_layout)
        sides = {"l":(size//2, 0), "r":(size//2, size-1), "t":(0, size//2), "b":(size-1, size//2)}
        names = {(size//2, 0):"l", (size//2, size-1):"r", (0, size//2):"t", (size-1, size//2):"b"}
        for r in range(len(mundane_layout)):
            for c in range(len(mundane_layout[0])):
                if mundane_layout[r][c] == ".":
                    nodes.add((r,c))

        dists = defaultdict(set)
        for start in names:
            d = dijkstra(start, lambda curr: get_mundane_adjs(curr, nodes))
            for adj in names:
                if adj == start:
                    continue
                if adj not in d:
                    continue
                dists[names[start]].add((names[adj], d[adj]))
        return dists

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

    opposites = {"l":"r", "r":"l", "t":"b", "b":"t"}
    dirs = {"l":(0,-1), "r":(0,1), "t":(-1,0), "b":(1,0)}
    #dirs = {(0,-1):"l", (0,1):"r", (-1,0):"t", (1,0):"b"}
    def get_recursive_adjs(curr, prev_dists):
        (r,c), dir = curr # for example (1,0), "l"
        for adj_dir, dist in prev_dists[(r,c)][dir]: # adjs inside the same cell
            yield ((r,c), adj_dir), dist

        # adjs in neighbouring cells
        dr,dc = dirs[dir]
        ar,ac = (r+dr, c+dc)
        if (ar,ac) in prev_dists:
            yield ((ar, ac), opposites[dir]), 1

    def get_expanded_index(curr, dir, index, size):
        r,c = curr
        if dir == "l":
            return index + r*size
        elif dir == "r":
            return index + r*size
        elif dir == "t":
            return index + c*size
        else:
            return index + c*size

    @cache
    def get_recursive_dists(room, expansions_left): # gets the adjs from the edges of the recursive room to the other edges in this form adjs["l"][8]["r"][5] where that returns the distance
        if expansions_left == 0:
            return get_mundane_dists(room)
        recursive_layout = rooms[room][1]
        prev_dists = {}
        for r in range(len(recursive_layout)):
            for c in range(len(recursive_layout[0])):
                prev_dists[(r,c)] = get_recursive_dists(recursive_layout[r][c], expansions_left-1)

        size = expansions_left ** len(recursive_layout) * len(recursive_layout) # Number of left openings at 0,0 room
        names = {(size//2, 0):"l", (size//2, size-1):"r", (0, size//2):"t", (size-1, size//2):"b"}
        print(len(recursive_layout))
        print(size, expansions_left)

        dists = defaultdict(set)
        for start, dir in names.items():
            d = dijkstra((start, dir), lambda curr: get_recursive_adjs(curr, prev_dists))
            for adj, adj_dir in names.items():
                if adj == start:
                    continue
                if (adj, adj_dir) not in d:
                    continue
                dists[names[start]].add((names[adj], d[(adj, adj_dir)]))
        return dists

        # for r,c in prev_adjs: # Now we need to link up the adjs from each possibly recursive room here
        #     for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
        #         neighbor = (r+dr, c+dc)
        #         if neighbor not in prev_adjs: # if the neighbour recursive room is not in the board
        #             continue

        # TODO: use dijkstra to find the dists from all edge opening to all other edge openings
        # TODO: so we need to run dijkstra on all the edge openings, so will iterate over the number of openings per side
        # and all the side, so we need to iterate through all the rooms on the sides
        # and then if we take the top we need to use "t" an iterate over opening/i in range(len(dists["l"])) since all the directions will always have the same number

        # here we should also use the dijkstras call we are going to use at the end of the whole problem once we call get_recursive_adjs("T", 8)...
        #prev_adjs = get_recursive_adjs(room)
        adjs = {}
        #adjs["T"]["l"][8]["r"][5]) # distance from 9th l to 6th r (0-indexed)

        # should create it based on a previous adjs, which could also be recursive, the base case would just be passing the actual mundane adjs into this, which would all be of length 1
        # number of openings on each edge is the sqrt of size of room (width/height of square) time the openings in each subroom, which is just the length of ont of the lists in prev_adjs, which will be 1 if mundane_adjs are passed
        # adjs["l"] is a list of n dictionaries where each ith dictionary maps the ith LEFT opening to another direction (r,t,b) list of distances to each of those
        # so if u wanted the distance from the third l to the second r you would do adjs["l"][3]["r"][2]



    def to_dict(obj):
        if isinstance(obj, defaultdict):
            return {k: to_dict(v) for k, v in obj.items()}
        return obj
    #print(to_dict(get_mundane_dists("T")))
    print(get_recursive_dists("T", 1))
    #print(mundane_adjs["t"]["l"][0]["b"][0]) # distance from 0th l to 0th r
    # will call this at the end to get the adjs for the final dijkstra call get_recursive_adjs("T", 8)

    # POSSIBLE GOOD SOLUTION, find recursive adjs for each room, so if each room is 5x5, find all dists from all of the directions to each of the other directions, there are 5 of each direction in the recursive map
    # then when we actually recurse and expand, we will need to connect each of the five openings in each side to the five openings of the neighbouring rooms

    # all the left and rights, and tops and bottoms will be aligned at any recursive depth, since they are always in the middle of the edge, so we don't need to store coordinates, just an ordering/list of eacj
    # direction (left, right, top, bottom), then can align the first right with the first left of the room to the right, second with second...
    # just try linking them up, input might be nice and lots wont have a link? how would that work though?
    # veyr likely we are going to need dijkstra at some point, weighted edges... need to find shortest path from any start to any end... just calculate all dists and choose lowest
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day12.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
