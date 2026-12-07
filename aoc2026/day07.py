
def solve(data):
    from collections import defaultdict
    from functools import cache
    part1 = part2 = 0
    lines = data.splitlines()
    coords = {}
    adjs = defaultdict(set)
    instructions = set()
    nodes = set()
    for line in lines:
        if "at" in line:
            src, pos = line.split(" is at ")
            r,c = map(int, pos.split(","))
            coords[src] = r + 1j*c
            instructions.add(("a", src, r + 1j*c))
            nodes.add(src)
        elif "from" in line:
            src, line = line.split(" is ")
            d, target = line.split(" from ")
            dr, dc = map(int, d.split(","))
            adjs[target].add(src)
            instructions.add(("f", src, target, dr+1j*dc))
            instructions.add(("f", target, src, -1*(dr+1j*dc)))
            nodes.add(src)
        else:
            src, others = line.split(" is between ")
            others = others.split(" and ")
            instructions.add(("b", src, *sorted(others)))
            nodes.add(src)
            for adj in others:
                adjs[adj].add(src)
    #print(instructions)

    changed = True
    while changed == True:
        changed = False
        new_instructions = set()
        to_remove = set()
        for instr in instructions:
            if instr[0] == "b":
                src, e1, e2 = instr[1:]
                new_instructions.add(("d", e1, *sorted([src, e2])))
                new_instructions.add(("d", e2, *sorted([src, e1])))

        for instr1 in instructions:
            for instr2 in instructions:
                if instr1 == instr2:
                    continue

                type1, type2 = instr1[0], instr2[0]

                if type1 == type2 == "b":
                    src1, b11, b12 = instr1[1:]
                    src2, b21, b22 = instr2[1:]
                    if b11 == b21 and b12 == b22: # they are both between the same variables, so they are 0 from eachother
                        new_instructions.add(("f", src1, src2, 0))
                        new_instructions.add(("f", src2, src1, 0))
                        to_remove.add(instr1)
                        to_remove.add(instr2)

                if type1 == type2 == "f":
                    src1, end1, d1 = instr1[1:]
                    src2, end2, d2 = instr2[1:]
                    if end1 == end2: # they are both a distance form the same variable
                        new_instructions.add(("f", src1, src2, d1-d2))
                        new_instructions.add(("f", src2, src1, d2-d1))
                        to_remove.add(instr1)
                        to_remove.add(instr2)
        s = len(instructions)
        instructions = instructions.union(new_instructions)
        if len(instructions) != s:
            changed = True


        # s = len(instructions)
        # instructions = instructions.difference(to_remove)
        # if len(instructions) != s:
        #     changed = True
        print(len(instructions))

    print(instructions)
    #print(instructions)
    #for i in instructions:
     #   print(i)

    cache = {}
    def evaluate(node, seen, depth):
        if node in cache:
            return cache[node]
        ans = set()
        for instr in instructions:
            if instr[1] != node:
                continue
            if instr in seen:
                continue
            t = instr[0]
            if t == "a":
                #print("AT ", node, depth)
                ans.add(instr[2])
            elif t == "f":
                e = evaluate(instr[2], seen.union({instr}), depth+1)
                if e == None:
                    continue
                ans.add(e + instr[3])
            elif t == "b":
                e1 = evaluate(instr[2], seen.union({instr}), depth+1)
                e2 = evaluate(instr[3], seen.union({instr}), depth+1)
                if e1 == None or e2 == None:
                    continue
                ans.add((e1+e2)/2)
            elif t == "d":
                #print("INSD", instr)
                e1 = evaluate(instr[2], seen.union({instr}), depth+1)
                e2 = evaluate(instr[3], seen.union({instr}), depth+1)
                if e1 == None or e2 == None:
                    continue
                ans.add(e1-e2+e1)

        for a in ans:
            if a != None:
                cache[node] = a
                return a
        #print("end", node, ans, len(seen))
        return None
# FRJKTS is -112,-25 from X
# FRJKTS is -100,-10 from JCKFKF
# JCKFKF is between BB and SDGDFD
# BTPGVF is between SDGDFD and BB
# BTPGVF is at 19,10
#
# TODO: PHJK is between BRBRD and GDSCRW... something about betwenn... a between b and c aslo says something about b and c

    print(evaluate("X", set(), 0))
    # all_instructions = set()
    # for src, instruction_set in instructions.items():
    #     for instruction in instruction_set:
    #         all_instructions.add((src, *instruction))
    # # for i1 in all_instructions:
    # #     for i2 in all_instructions:
    # #         if i1 == i2:
    # #             continue
    # #         if i1[1] == i2[1] == "b":
    # #             # something can be between two unknowns and something else can also be between those two unknowns, so set coords equal to coords of that other thing
    # #             if i1[2] == i2[2] and i1[3] == i1[3]: # If its a same betweener:
    # #                 # create new instruction where both nodes are 0 from eachother
    # #                 node1, node2 = i1[0], i2[0]
    # #                 instructions[node1].add(("f", node2, 0))
    # #                 instructions[node2].add(("f", node1, 0))
    # #         elif i1[1] == i2[1] == "f":
    # #             if i1[2] == i2[2]: # If its a same from
    # #                 node1, node2 = i1[0], i2[0]
    # #                 x, y = i1[3], i2[3]
    # #                 instructions[node1].add(("f", node2, y - x))
    # #                 instructions[node2].add(("f", node1, x - y))

    # # !!! TODO: might have to do double way insturctions like from is also to in the negative

    # @cache
    # def evaluate_old(target):
    #     print(target)
    #     if target in coords:
    #         return coords[target]
    #     instructionss = instructions[target]
    #     for instruction in instructionss:
    #         if instruction[0] == "b":
    #             node1, node2 = instruction[1:]
    #             if node1 in coords and node2 in coords:
    #                 return (coords[node1] + coords[node2])/2
    #             else:
    #                 return (evaluate_old(node1) + evaluate_old(node2))/2
    #         else:
    #             node, d = instruction[1:]
    #             if node in coords:
    #                 return coords[node] + d
    #             else:
    #                 return evaluate_old(node) + d


    # # ('f', "y", d1)
    # # src = y + d1
    # # (x, f, y, d2)
    # # x = y + d2
    # # x -d2 = y
    # # src = x + d1 - d2


    # def get_adjs(instr):
    #     if instr[0] == "f":
    #         y, d1 = instr[1:]
    #         for instruction in all_instructions:
    #             x = instruction[0]
    #             if x == y and instruction[1] == "f":
    #                 d2 = instruction[3]
    #                 yield ("f", x, d1 - d2)
    #     else:
    #         node1, node2 = instr[1:]

    # for i in get_adjs(('f', "FRJKTS", 112+25j)):
    #     print(i)
    # q = []
    # seen = set()
    # indegree = defaultdict(int)
    # for node in adjs:
    #     for adj in adjs[node]:
    #         indegree[adj] += 1
    # for node in nodes:
    #     if indegree[node] == 0:
    #         q.append(node)
    #print(q)
    # while q:
    #     curr = q.pop(0)
    #     if curr not in coords:
    #         coords[curr] = evaluate(curr, coords)
    #     for adj in adjs[curr]:
    #         indegree[adj] -= 1
    #         if indegree[adj] == 0:
    #             q.append(adj)
    # print(coords["BTPGVF"])
    #print(all_instructions)
    # print(instructions["FRJKTS"])
    # print(instructions["JCKFKF"])
    # print(instructions["X"])
    # print(instructions["BTPGVF"])
    # print(instructions["DT"])
    # print(instructions["VRRPNB"])
    # print(instructions["MC"])
    #print(evaluate("X"))
    #print(instructions["NTHSMV"])
    #print(instructions["PTSCQP"])
    #print(evaluate("SHOVEL"))
    #print(instructions["X"])
    #print(evaluate("X", coords))
    #

# wont always be able to evaluate somethibg... something swill be unkown forever but will act has in between vairabels
# like if x and y are both between w and z... w and z can be unknown but x and y are equal


# something can be between two unknowns and something else can also be between those two unknowns, so set coords equal to coords of that other thing
# so create insturction where it is 0 from the other one
#
# something can be x from a node1 and also y from node2, making something = node1 + x = node2 + y => node1 = node2 + y -x
# so make a new instruction that does this
#
# something can be
# FRJKTS is -112,-25 from X
# FRJKTS is -112,-25 from JCKFKF

# JCKFKF is between BB and SDGDFD
# BTPGVF is between SDGDFD and BB
# BTPGVF is between DT and PTSCQP
# DT is +280,+2 from VRRPNB

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day07.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
