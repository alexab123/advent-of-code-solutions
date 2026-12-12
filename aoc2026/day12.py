from functools import lru_cache


def solve(data):
    from collections import defaultdict
    from heapq import heappush, heappop
    from functools import lru_cache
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
    @lru_cache
    def get_mundane_dists(room): # dists from edges to other edges
        nodes = set()
        left = right = top = bottom = (-1,-1)
        mundane_layout = rooms[room][0] # Gets the mundane layout for this room
        for r in range(len(mundane_layout)):
            for c in range(len(mundane_layout[0])):
                if mundane_layout[r][c] == ".":
                    nodes.add((r,c))
                    if r == 0:
                        top = (r,c)
                    elif r == len(mundane_layout)-1:
                        bottom = (r,c)
                    elif c == 0:
                        left = (r,c)
                    elif c == len(mundane_layout[0])-1:
                        right = (r,c)
        dists = {}
        for name in "lrtb":
            dists[name] = [dict()]
        names = {left:"l", right:"r", top:"t", bottom:"b"}
        for start in names:
            d = dijkstra(start, names.keys(), lambda curr: get_mundane_adjs(curr, nodes))
            for other in names:
                if other == start:
                    continue
                if other in d:
                    dists[names[start]][0][names[other]] = [d[other]]
                else:
                    dists[names[start]][0][names[other]] = [None]
        return dists



    def dijkstra(start, targets, get_adjs):
        dists = {start: 0}
        visited = set()
        counter = 0
        q = [(0, 0, start)]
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
        target_dists = {}
        for target in targets:
            if target == start:
                continue
            if target not in dists:
                continue
            target_dists[target] = dists[target]
        return dists

    def get_linked_adjs(curr, dists):
        pass
        # curr should be a tuple like this ((r,c), dir, i)
        #
        # Takes an dists dictionary that you access like this dists[(1,0)]["l"][8]["r"][5]) (returns distance from the 8th left to the 5th r of the recursive room at (1,0))
        # and it needs to return all the adjs of a specific point (r,c)... how should it return the adjs? well we need to state that for example
        # the 5 "r" is connected to the 5th "l" in the node to the right
        # r,c = curr
        # for dr, dc in dirs:
        #     neighbour = (r+dr, c+dc)
        #     if neighbour not in dists:
        #         continue
        # can rework this into maybe not even a function... can structure nodes as ((r,c), dir, i) so like ((1,0), "l", 5),
        # then we just need to get adjs and distances which for this would be ((r,c+1), "r", 5), with a distance of 1
        # if (r+1,c) in dists
        # if (r-1, c) in dists
        # if (r+1,c) in dists
        # if (r-1, c) in dists

    opposites = {"l":"r", "r":"l", "t":"b", "b":"t"}
    dirs = {"l":(0,-1), "r":(0,1), "t":(-1,0), "b":(1,0)}
    def get_recursive_adjs(curr, prev_dists):
        (r,c), direction, index = curr # for example (1,0), "l", 5
        opposite = opposites[direction]
        dc,dr = dirs[direction]
        adj = (r+dr, c+dc)
        if adj in prev_dists:
            yield (adj, opposite, index), 1
        size = len(prev_dists[(r,c)][direction])
        for i in range(size):
            for d in "lrtb":
                if d == direction:
                    continue
                dist = prev_dists[(r,c)][direction][index][d][i]
                if dist != None:
                    yield ((r,c), d, i), dist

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

    @lru_cache
    def get_recursive_dists(room, expansions_left): # gets the adjs from the edges of the recursive room to the other edges in this form adjs["l"][8]["r"][5] where that returns the distance

        print(expansions_left, room)
        if expansions_left == 0:
            return get_mundane_dists(room)
        recursive_layout = rooms[room][1]
        prev_dists = {}
        for r in range(len(recursive_layout)):
            for c in range(len(recursive_layout[0])):
                prev_dists[(r,c)] = get_recursive_dists(recursive_layout[r][c], expansions_left-1)
        size = len(prev_dists[(0,0)]["l"]) # Number of left openings at 0,0 room
        expanded_size = size * len(recursive_layout)
        edges = set()
        for r in range(len(recursive_layout)):
            for i in range(size):
                edges.add(((r,0), "l", i))
                edges.add(((r,len(recursive_layout[0])-1), "r", i))
        for c in range(len(recursive_layout[0])):
            for i in range(size):
                edges.add(((0,c), "t", i))
                edges.add(((len(recursive_layout)-1,c), "b", i))

        dists = {}
        for dir in "lrtb":
            dists[dir] = [dict() for _ in range(expanded_size)]
            for i in range(expanded_size):
                dists[dir][i] = dict()
                for d in "lrtb":
                    dists[dir][i][d] = [None for _ in range(expanded_size)]

        for start in edges:
            (r,c), dir, index = start
            d = dijkstra(start, edges, lambda curr: get_recursive_adjs(curr, prev_dists))
            for edge in edges:
                if edge == start:
                    continue
                if edge not in d:
                    continue
                (ar, ac), adj_dir, adj_index = edge
                expanded_index = get_expanded_index((r,c), dir, index, size)
                adj_expanded_index = get_expanded_index((ar,ac), adj_dir, adj_index, size)
                dists[dir][expanded_index][adj_dir][adj_expanded_index] = d[edge]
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




    mundane_adjs = {}
    # for room in rooms:
    #     mundane_adjs[room] = get_mundane_dists(room)
    recursive_adjs = {}
    #print(get_mundane_dists("9"))
    print(get_recursive_dists("T", 8)["l"][2]["r"][2])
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
