from collections import defaultdict


def solve(data):
    part1 = part2 = 0
    lines = data.splitlines()
    instructions = set()
    dp = {}
    nodes = set()
    starts = set()
    for line in lines:
        if "at" in line:
            src, pos = line.split(" is at ")
            r,c = map(int, pos.split(","))
            instructions.add(("a", src, r + 1j*c))
            starts.add(src)
            dp[src] = r+1j*c
            nodes.add(src)
        elif "from" in line:
            src, line = line.split(" is ")
            d, target = line.split(" from ")
            dr, dc = map(int, d.split(","))
            instructions.add(("f", src, target, dr+1j*dc))
            instructions.add(("f", target, src, -1*(dr+1j*dc)))
            nodes.add(src)
            nodes.add(target)

        else:
            src, others = line.split(" is between ")
            e1, e2 = others.split(" and ")
            instructions.add(("b", src, *sorted([e1, e2])))
            instructions.add(("d", e1, src, e2))
            instructions.add(("d", e2, src, e1))
            nodes.add(src)
            nodes.add(e1)
            nodes.add(e2)

    for instr1 in instructions.copy():
        for instr2 in instructions.copy():
            if instr1 == instr2:
                continue
            if instr1[0] == instr2[0] == "b":
                src1, e11, e12 = instr1[1:]
                src2, e21, e22 = instr2[1:]
                if src1 == src2 and e11 == e21:
                    instructions.add(("f", e12, e22, 0))
                    instructions.add(("f", e22, e12, 0))
                if src1 == src2 and e12 == e22:
                    instructions.add(("f", e11, e21, 0))
                    instructions.add(("f", e21, e11, 0))


    parent = dict() # find edges that are equidistant ot each other using union find
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]
    def union(node1, node2):
        root1, root2 = find(node1), find(node2)
        if root1 != root2:
            parent[root1] = root2

    for n1 in nodes: # Initialize all edges as their own parent
        for n2 in nodes:
            if n1 == n2:
                continue
            e1 = (n1, n2)
            e2 = (n2, n1)
            parent[e1] = e1
            parent[e2] = e2

    for instr in instructions:
        t = instr[0]
        if t == "b":
            src, e1, e2 = instr[1], instr[2], instr[3]
            union((e1, src), (src, e2))
            union((src, e1), (e2, src))
    groups = defaultdict(set)
    for edge in parent:
        groups[find(edge)].add(edge)

    print()
    edge_vectors = {}
    positions = {}
    for instr in instructions:
        t = instr[0]
        if t == "a":
            positions[instr[1]] = instr[2]
        elif t == "f":
            edge_vectors[find((instr[2], instr[1]))] = instr[3]
            edge_vectors[find((instr[1], instr[2]))] = -instr[3]
    for node1 in nodes:
        for node2 in nodes:
            if node1 == node2:
                continue
            if node1 in positions and node2 in positions:
                edge_vectors[find((node1, node2))] = positions[node2] - positions[node1]
                edge_vectors[find((node2, node1))] = positions[node1] - positions[node2]
    #print(edge_vectors)
    #print(edge_vectors[find(("c", "a"))])
    # {('TJ', 'KB'), ('FTB', 'KB'), ('KB', 'TBH')}
    # so FTB and TJ should be equal
    def relax_vectors(discovered):
        pass
    def get_vector(start, end):
        if start in positions and end in positions:
            return positions[end] - positions[start]
        if (start, end) in edge_vectors:
            return edge_vectors[find((start, end))]
    # a = (b+c)/2 ; a is between b and c
    # 2a-c = b
    # 2a-b = c

    # c = (a+x)/2 c is between a and x
    # 2c-a = x
    # -> 4a-2b-a=x -> 3a-2b=x
    for instr1 in instructions.copy():
        for instr2 in instructions.copy():
            if instr1 == instr2:
                continue
            t1, src1 = instr1[0], instr1[1]
            t2, src2 = instr2[0], instr2[1]
            if t1 == t2 == "b" or t1 == t2 == "d":
                e11, e12 = instr1[2], instr1[3]
                e21, e22 = instr2[2], instr2[3]
                if e11 == e21 and e12 == e22:
                    instructions.add(("f", src1, src2, 0))
                    instructions.add(("f", src2, src1, 0))

    # a = 2x-y ->
    # b = 2y-x


    # a is 10 from b
    # c is 20 from b
    adjs = defaultdict(set)
    for instr in instructions:
        t, src = instr[0], instr[1]
        if t == "f":
            adjs[src].add(instr[2])
        elif t == "b" or t == "d":
            adjs[src].add(instr[2])
            adjs[src].add(instr[3])

    def relax():
        r = False
        for l in groups.values():
            if len(l) > 2:
                seen = set()
                all_nodes = set()
                for edge in l:
                    for node in edge:
                        all_nodes.add(node)
                        if node in dp:
                            seen.add(node)
                if len(seen) == 2:
                    seen1, seen2 = list(seen)
                    if dp[seen1] == dp[seen2]:
                        for node in all_nodes:
                            dp[node] = dp[seen1]
                        print(l, seen)
                    r = True
        return r

    #then we know that a = b+10 and c = b+20 so we also know that c = a-10+20... so if we know a or c then we know the other... but if we know a or c then we must also know b so it doesnt matter
    changes = 1
    while changes > 0:
        changes = 0
        #print(len(dp))
        for instr in instructions.copy():
            t, src = instr[0], instr[1]
            if src in dp:
                instructions.remove(instr)
                changes += 1
            elif t == "f":
                if instr[2] in dp:
                    dp[src] = dp[instr[2]] + instr[3]
                    changes += 1
                    instructions.remove(instr)
            elif t == "b":
                if instr[2] in dp and instr[3] in dp:
                    dp[src] = (dp[instr[2]] + dp[instr[3]])/2
                    changes += 1
                    instructions.remove(instr)
            elif t == "d":
                if instr[2] in dp and instr[3] in dp:
                    dp[src] = 2*dp[instr[2]] - dp[instr[3]]
                    changes += 1
                    instructions.remove(instr)
        if relax():
            changes += 1
        print(len(dp))
        # a is between c and b
        # c is between x and a
        # x is at 10,0
        # b is at 19,0

    # for l in groups.values():
    #     if len(l) > 2:
    #         seen = set()
    #         for edge in l:
    #             for node in edge:
    #                 if node in dp:
    #                     seen.add(node)
    #         if len(seen) == 2:
    #             print(l, seen)
    #
    #print(dp["X"])
    target = "SHOVEL"
    q = [target]
    seen = set(q)
    while q:
        curr = q.pop(0)
        if curr in dp:
            dp.pop(curr)

        else:
            pass
            #print(curr)
        for adj in adjs[curr]:
            if adj not in seen:
                q.append(adj)
                seen.add(adj)
    print(len(starts))
    starts = starts.difference(seen)
    print(len(starts))
    target = "VM"
    q = [target]
    seen = set(q)
    while q:
        curr = q.pop(0)
        if curr in dp:
            if curr in starts:
                print("STARTS:", curr)
            else:
                print("DP:", curr, dp[curr])

        else:
            print(curr)
        for adj in adjs[curr]:
            if adj not in seen:
                q.append(adj)
                seen.add(adj)

    edges = set()
    for src in adjs:
        for adj in adjs[src]:
            edges.add((src, adj))
    import networkx as nx
    import matplotlib.pyplot as plt
    G = nx.from_edgelist(edges)

    # Compute node positions using a layout algorithm
    pos = nx.spring_layout(G, seed=42)

    # Customize styling
    plt.figure(figsize=(14, 8))
    nx.draw_networkx(
        G,
        pos=pos,
        with_labels=True,
        node_color="skyblue",
        node_size=1,
        edge_color="gray",
        font_size=6,
        font_weight="bold"
    )

    plt.axis("off")  # Hide the outer border/axes
    plt.savefig("graph.png", dpi=300)  # Save to file if needed
    plt.show()
    for root in starts:
        paths = list(nx.all_simple_paths(G, source=root, target="X"))
        break
    print(paths)
    print('---------')
    print(len(starts.intersection(seen)))
    print(len(starts.difference(seen)))
    print(len(seen))
    print(len(starts))
    print(dp["BFQ"])
    # RB
    # print(dp["RSCC"])
    # print(dp["MDC"])
    # print(dp["RDFDBK"])
    # print(dp["RDFDBK"])
    # print(dp["RDFDBK"])
    # print(dp["GPVS"])
    # print(dp["WBW"])
    # print(dp["RB"])
#12504,12494 wrong
#13760,11695 wrong
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day07.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
