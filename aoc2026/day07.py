



def solve(data):
    from collections import defaultdict
    import sympy as sp
    vars = set()
    knowns = {}
    eqs = set()
    lines = data.splitlines()
    adjs = defaultdict(set)
    instructions = set()
    for line in lines:
        if "at" in line:
            src, pos = line.split(" is at ")
            r,c = map(int, pos.split(","))
            instructions.add(('a', src, r, c))
            # src1, src2 = sp.symbols(f"{src}1 {src}2")
            # knowns[src1] = r
            # knowns[src2] = c
            # vars.add(src1)
            # vars.add(src2)
        elif "from" in line:
            src, line = line.split(" is ")
            d, dst = line.split(" from ")
            dr, dc = map(int, d.split(","))
            instructions.add(('f', src, dst, dr, dc))
            adjs[src].add(dst)
            adjs[dst].add(src)
            # src1, src2 = sp.symbols(f"{src}1 {src}2")
            # dst1, dst2 = sp.symbols(f"{dst}1 {dst}2")
            # eq1 = sp.Eq(dst1+dr-src1, 0)
            # eq2 = sp.Eq(dst2+dc-src2, 0)
            # eqs.add(eq1)
            # eqs.add(eq2)
            # vars.add(src1)
            # vars.add(src2)
            # vars.add(dst1)
            # vars.add(dst2)
        else:
            src, others = line.split(" is between ")
            dst1, dst2 = others.split(" and ")
            instructions.add(('b', src, dst1, dst2))
            adjs[src].add(dst1)
            adjs[dst1].add(src)
            adjs[src].add(dst2)
            adjs[dst2].add(src)
            # src1, src2 = sp.symbols(f"{src}1 {src}2")
            # dst11, dst12 = sp.symbols(f"{dst1}1 {dst1}2")
            # dst21, dst22 = sp.symbols(f"{dst2}1 {dst2}2")
            # eq1 = sp.Eq((dst11+dst21)/2-src1, 0)
            # eq2 = sp.Eq((dst12+dst22)/2-src2, 0)
            # eqs.add(eq1)
            # eqs.add(eq2)
            # vars.add(src1)
            # vars.add(src2)
            # vars.add(dst11)
            # vars.add(dst12)
            # vars.add(dst21)
            # vars.add(dst22)

    q = ["SHOVEL", "X"]
    seen = set(q)
    while q:
        curr = q.pop(0)
        for adj in adjs[curr]:
            if adj in seen:
                continue
            q.append(adj)
            seen.add(adj)
    print(len(seen))
    for line in lines:
        if "at" in line:
            src, pos = line.split(" is at ")
            if src not in seen:
                continue
            r,c = map(int, pos.split(","))
            instructions.add(('a', src, r, c))
            src1, src2 = sp.symbols(f"{src}1 {src}2")
            knowns[src1] = r
            knowns[src2] = c
            vars.add(src1)
            vars.add(src2)
        elif "from" in line:
            src, line = line.split(" is ")
            d, dst = line.split(" from ")
            if src not in seen or dst not in seen:
                continue
            dr, dc = map(int, d.split(","))
            instructions.add(('f', src, dst, dr, dc))
            src1, src2 = sp.symbols(f"{src}1 {src}2")
            dst1, dst2 = sp.symbols(f"{dst}1 {dst}2")
            eq1 = sp.Eq(dst1+dr-src1, 0)
            eq2 = sp.Eq(dst2+dc-src2, 0)
            eqs.add(eq1)
            eqs.add(eq2)
            vars.add(src1)
            vars.add(src2)
            vars.add(dst1)
            vars.add(dst2)
        else:
            src, others = line.split(" is between ")
            dst1, dst2 = others.split(" and ")
            if src not in seen or dst1 not in seen or dst2 not in seen:
                continue
            instructions.add(('b', src, dst1, dst2))
            src1, src2 = sp.symbols(f"{src}1 {src}2")
            dst11, dst12 = sp.symbols(f"{dst1}1 {dst1}2")
            dst21, dst22 = sp.symbols(f"{dst2}1 {dst2}2")
            eq1 = sp.Eq((dst11+dst21)/2-src1, 0)
            eq2 = sp.Eq((dst12+dst22)/2-src2, 0)
            eqs.add(eq1)
            eqs.add(eq2)
            vars.add(src1)
            vars.add(src2)
            vars.add(dst11)
            vars.add(dst12)
            vars.add(dst21)
            vars.add(dst22)

    sub_eqs = [eq.subs(knowns) for eq in eqs]
    unknowns = [v for v in vars if v not in knowns]

    solution = next(iter(sp.linsolve(sub_eqs, unknowns)))
    sol = knowns | dict(zip(unknowns, solution))
    part1 = (sol[sp.Symbol("SHOVEL1")], sol[sp.Symbol("SHOVEL2")])
    part2 = (sol[sp.Symbol("X1")], sol[sp.Symbol("X2")])
    return part1, part2
    instructions = set()
    dp = {}
    nodes = set()
    starts = set()
#     for line in lines:
#         if "at" in line:
#             src, pos = line.split(" is at ")
#             r,c = map(int, pos.split(","))
#             instructions.add(("a", src, r + 1j*c))
#             starts.add(src)
#             dp[src] = r+1j*c
#             nodes.add(src)
#         elif "from" in line:
#             src, line = line.split(" is ")
#             d, target = line.split(" from ")
#             dr, dc = map(int, d.split(","))
#             instructions.add(("f", src, target, dr+1j*dc))
#             instructions.add(("f", target, src, -1*(dr+1j*dc)))
#             nodes.add(src)
#             nodes.add(target)

#         else:
#             src, others = line.split(" is between ")
#             e1, e2 = others.split(" and ")
#             instructions.add(("b", src, *sorted([e1, e2])))
#             instructions.add(("d", e1, src, e2))
#             instructions.add(("d", e2, src, e1))
#             nodes.add(src)
#             nodes.add(e1)
#             nodes.add(e2)

#     for instr1 in instructions.copy():
#         for instr2 in instructions.copy():
#             if instr1 == instr2:
#                 continue
#             if instr1[0] == instr2[0] == "b":
#                 src1, e11, e12 = instr1[1:]
#                 src2, e21, e22 = instr2[1:]
#                 if src1 == src2 and e11 == e21:
#                     instructions.add(("f", e12, e22, 0))
#                     instructions.add(("f", e22, e12, 0))
#                 if src1 == src2 and e12 == e22:
#                     instructions.add(("f", e11, e21, 0))
#                     instructions.add(("f", e21, e11, 0))



#     # # c = (a+x)/2 c is between a and x
#     # # 2c-a = x
#     # # -> 4a-2b-a=x -> 3a-2b=x
#     for instr1 in instructions.copy():
#         for instr2 in instructions.copy():
#             if instr1 == instr2:
#                 continue
#             t1, src1 = instr1[0], instr1[1]
#             t2, src2 = instr2[0], instr2[1]
#             if t1 == t2 == "b" or t1 == t2 == "d":
#                 e11, e12 = instr1[2], instr1[3]
#                 e21, e22 = instr2[2], instr2[3]
#                 if e11 == e21 and e12 == e22:
#                     instructions.add(("f", src1, src2, 0))
#                     instructions.add(("f", src2, src1, 0))

#     # a = 2x-y ->
#     # b = 2y-x
#     print(instructions)
#     #then we know that a = b+10 and c = b+20 so we also know that c = a-10+20... so if we know a or c then we know the other... but if we know a or c then we must also know b so it doesnt matter
#     changes = 1
#     while changes > 0:
#         changes = 0
#         #print(len(dp))
#         for instr in instructions.copy():
#             t, src = instr[0], instr[1]
#             if src in dp:
#                 instructions.remove(instr)
#                 changes += 1
#             elif t == "f":
#                 if instr[2] in dp:
#                     dp[src] = dp[instr[2]] + instr[3]
#                     changes += 1
#                     instructions.remove(instr)
#             elif t == "b":
#                 if instr[2] in dp and instr[3] in dp:
#                     dp[src] = (dp[instr[2]] + dp[instr[3]])/2
#                     changes += 1
#                     instructions.remove(instr)
#             elif t == "d":
#                 if instr[2] in dp and instr[3] in dp:
#                     dp[src] = 2*dp[instr[2]] - dp[instr[3]]
#                     changes += 1
#                     instructions.remove(instr)
#         print(len(dp))
#         # a is between c and b
#         # c is between x and a
#         # x is at 10,0
#         # b is at 19,0

#     # for l in groups.values():
#     #     if len(l) > 2:
#     #         seen = set()
#     #         for edge in l:
#     #             for node in edge:
#     #                 if node in dp:
#     #                     seen.add(node)
#     #         if len(seen) == 2:
#     #             print(l, seen)
#     #
#     #print(dp["X"])
#     # RB
#     # print(dp["RSCC"])
#     # print(dp["MDC"])
#     # print(dp["RDFDBK"])
#     # print(dp["RDFDBK"])
#     # print(dp["RDFDBK"])
#     # print(dp["GPVS"])
#     # print(dp["WBW"])
#     # print(dp["RB"])
# #12504,12494 wrong
# #13760,11695 wrong
#     return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day07.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
