def solve(data):
    lines = data.splitlines()
    instructions = []
    def p1(acc, lines):
        for line in lines:
            line = line[6:]
            line = line.split(" ")
            cond = None
            if len(line) > 3:
                cond = (line[-2], int(line[-1]))
            if cond != None:
                if cond[0] == "<":
                    if not (acc < cond[1]):
                        continue
                else:
                    if not (acc > cond[1]):
                        continue
            if line[1] == "+":
                acc += int(line[2])
            elif line[1] == "-":
                acc = int(line[0]) - acc
        return acc
    global part2
    part2 = 0
    seen = set()
    def dfs(acc, index):
        global part2
        if index == -1:
            if acc in seen:
                return
            if part2 % 10000 == 0:
                pass
                #print(part2)
            #part2 += 1
            seen.add(acc)
            return
        line = lines[index]
        after_acc = acc
        before_acc = acc # before applying this operation (which is after we apply the operation in this dfs since we are traversing lines in reverse)
        if line[1] == "+":
            before_acc -= int(line[2]) # minus since we are going in reverse
        else:
            before_acc = int(line[0]) - before_acc
        if len(line) == 3:
            dfs(before_acc, index-1)
        else:
            cond = (line[-2], int(line[-1]))
            if not condition_satisfied(after_acc, cond):
                dfs(after_acc, index-1)
                if condition_satisfied(before_acc, cond):
                    dfs(before_acc, index-1)
            else:
                dfs(before_acc, index-1)
        return
    # 7 - (-1,10) if < 0
    # satisfied_after_r, not_satisfied_after_r = (-1,0), (0,10)
    # satisfied_before_r, not_satisfied_before_r = (-3,0), (0,8)
    # satisfited_before maps to
    # so if we have (-1,10) after... what ranges should we dfs on?
    # only dfs on the intersection of the not satisfied after and the satisfied before? not the intersection exactly but something...
    #
    # -1 -> 8
    # 0 -> 7
    # 10 -> -3
    # -
    # 3 -> 2
    # 4 -> 1
    # 5 -> 0
    # 6 -> -1
    # 7 -> -2
    # 8 -> -3
    # 9 -> -4
    # 10 -> -5
    #
    # (-5, 2)



# (0,5) - want everything that gives any number in (0,5)

# (2,5) -> (2,5), this is the range from the after that doesnt satisfy, it is always included in the adjacents
#                 apply_reverse((2,5)) = (1,4) -> split_satisfy((1,4))[0], only get the range that is satisfied = (1,2)

# (0,2) this range does satisfy-> adjs include apply_reverse((0,2))


# 4 -> 5
# acc acc + 1 if acc < 5

# 5 -> 5


    def apply_line_reverse(line, r):
        s,e = r
        if line[1] == "+":
            s -= int(line[2]) # minus since we are going in reverse
            e -= int(line[2]) # minus since we are going in reverse
        else:
            s = int(line[0]) - s + 1
            e = int(line[0]) - e + 1
        return (min(s,e), max(s,e))

    #(2380, 2381) ('>', 2380)
    def split_range_cond(r, cond): # returns a tuple where the first tuple is the part of the range that satisfies cond, the second part is the range that doenst
        boundary = int(cond[-1])
        dir = cond[0]
        s,e = r
        if s <= boundary < e: # ranges are (inclusive, exclusive)
            if dir == "<":
                return (s, boundary), (boundary, e)
            else:
                return (boundary+1, e), (s, boundary+1)
        else:
            if dir == "<":
                if s < boundary: # then it satisfies
                    return r, None
                return None, r
            else:
                if s > boundary: # then it satisfies
                    return r, None
                return None, r
    def can_combine_ranges(r1, r2):
        if r2[0] < r1[0]:
            r1,r2 = r2,r1
        return r2[0] <= r1[1]
    #return 0,0
    def combine_ranges(r1, r2):
        s1,e1 = r1
        s2,e2 = r2
        return (min(s1,s2), max(e1,e2))

        # acc = acc + 1 if acc < 1000
        # 1000 -> false -> 1000 (false)
        # 999 -> true -> 1000 (false) # since 1000 (after) does not satisfy, we need to check if 1000-1 does satisfy, if it does, then dfs it. In any case, dfs 1000 too
        # 10 -> true -> 11 (true) since 11 does satisfy, need to check if 11-1 also satisfies

        # only special case is if it doesnt satisfy after, because then we defintely coudlve come from what it is after, but also couldve came from prev_acc if it does satisfy

        # can never go from false to true since it wouldnt change
        # can go from true to true or false, can go from false to false. so if we are false, we need to check`
    def condition_satisfied(acc, cond):
        if cond[0] == "<":
            return (acc < cond[1])
        else:
            return (acc > cond[1])
    plines = lines.copy()
    target = 2026
    part1 = p1(target, plines.copy())
    for i in range(len(lines)):
        line = lines[i]
        line = line[6:].split(" ")
        lines[i] = line
    #part2 = len(dfs(target, lines[::-1]))
    #dfs(target, len(lines)-1)
    #dfs_range((2026,2027), len(lines)-1)
    def combine_all(q):
        q = sorted(q)
        i = 0
        while i < len(q)-1:
            if can_combine_ranges(q[i], q[i+1]):
                q.pop(0)
                q[1] = combine_ranges(q[i], q[i+1])
            else:
                i += 1
        return q
    total = set()
    q = [((target,target+1), len(lines)-1)]

    # while q:
    #     curr_layer = set()
    #     r, i = q.pop()
    #     curr_layer.add((r,i))
    #     if r[0] == r[1]:
    #         continue
    #     if i == -1:
    #         s,e = r
    #         part2 += e-s
    #         if part2 % 1000000 == 0:
    #             print(r, e-s)
    #             print(part2)
    #         #total.add(r)
    #         continue
    #     line = lines[i]
    #     if len(line) == 3:
    #         q.append((apply_line_reverse(line, r), i-1))
    #     else:
    #         cond = (line[-2], int(line[-1]))
    #         satisfied_after_r, not_satisfied_after_r = split_range_cond(r, cond)
    #         if not_satisfied_after_r != None:
    #             #q.append((not_satisfied_after_r, i-1))
    #             satisfied_before = split_range_cond(apply_line_reverse(line, not_satisfied_after_r), cond)[0]
    #             if satisfied_before != None:
    #                 #q.append((satisfied_before, i-1))

    #                 r1, r2 = satisfied_before, not_satisfied_after_r
    #                 #q.append((r1, i-1))
    #                 if can_combine_ranges(r1,r2):
    #                     q.append((combine_ranges(r1,r2), i-1))
    #                 else:
    #                     q.append((r1, i-1))
    #                     q.append((r2, i-1))


    #             else:
    #                 q.append((not_satisfied_after_r, i-1))

    #         if satisfied_after_r != None:
    #             satisfied_before = split_range_cond(apply_line_reverse(line, satisfied_after_r), cond)[0]
    #             if satisfied_before != None:
    #                 if (satisfied_before[0] == satisfied_before[1]):
    #                     print("ASDH",satisfied_after_r)
    #                     print(line, apply_line_reverse(line, satisfied_after_r))
    #                     print(cond, split_range_cond(apply_line_reverse(line, satisfied_after_r), cond)[0])
    #                     print(satisfied_before)
    #                     print()
    #                 q.append((satisfied_before, i-1))
    # print(total)



    def preimage(r, line):
        preimages = set()
        if len(line) == 3:
            preimages.add(apply_line_reverse(line, r))
        else:
            cond = (line[-2], int(line[-1]))
            satisfied_after_r, not_satisfied_after_r = split_range_cond(r, cond)
            if not_satisfied_after_r != None:
                preimages.add(not_satisfied_after_r)
                satisfied_before = split_range_cond(apply_line_reverse(line, not_satisfied_after_r), cond)[0]
                if satisfied_before != None:
                    preimages.add(satisfied_before)
            if satisfied_after_r != None:
                satisfied_before = split_range_cond(apply_line_reverse(line, satisfied_after_r), cond)[0]
                if satisfied_before != None:
                    preimages.add(satisfied_before)
        return preimages

    def merge(ints):
        ints = sorted(ints)
        merged = []
        merged.append(ints.pop(0))
        for r2 in sorted(ints):
            r1 = merged[-1]
            if not can_combine_ranges(r1, r2):
                merged.append(r2)
            else:
                merged[-1] = combine_ranges(r1,r2)
        return merged
    print("merge",merge([(2384, 2385), (2385, 2386)]))
    print()
    ints = {(2026,2027)}
    for line in lines[::-1]:
        new_ints = set()
        for r in ints:
            new_ints.update(preimage(r, line))
        ints = merge(new_ints)
    print(len(ints))
    for r in ints:
        s,e = r
        part2 += e-s

    #print(p2 == seen)

            # (0,5) - want everything that gives any number in (0,5)

            # (2,5) -> (2,5), this is the range from the after that doesnt satisfy, it is always included in the adjacents
            #                 apply_reverse((2,5)) = (1,4) -> split_satisfy((1,4))[0], only get the range that is satisfied = (1,2)

            # (0,2) this range does satisfy-> adjs include apply_reverse((0,2))


            # 4 -> 5
            # acc acc + 1 if acc < 5

            # 5 -> 5

        # COMBINE RANGES IN QUEUE
        #
        #
        # 1 -> 4
        # (2,5) -> (2,5), because

        # want (0,5),
        # split_after() = (0,2), (2,5)
        # apply_reverse((2,5)) = (1,3)
        # # 0 -> 5
        # # 1 -> 4
        # # 2 -> 3
        # # 3 -> 2

        # # 2 -> 3
        # # 3 -> 2
        # # 4 -> 1
        # # 5 -> 0
        # before() =

        # if a number satisfies AFTER applying, then it can only come from something that also satisfies
        # if a number does NOT satisfy AFTER applying, then it can come from something that also did not satisfy, but also couldve came from something that did but no longer does


        # always include split_after[1] # if it doesnt satisfy after, we couldve got there from this
        # also need to check apply_reverse(split_after[1]) ...

    # print(4769-2386)
    # print(4769-2385)
    # print(apply_line_reverse(lines[0], (10,20)))
    return part1, part2
    # 7 - (-1,10) if < 0
    # satisfied_after_r, not_satisfied_after_r = (-1,0), (0,10)
    # satisfied_before_r, not_satisfied_before_r = (-3,0), (0,8)
    #
    # we have (-1,10) after... what could we have had before?
    # could have apply_line_reverse(satisfied_after_r), which would be 7 - (-1,0) = (7,8)
    # could have not_satisfied_after, which is (0,10)
    #
    #
    #

    # 10 -> false -> 10 . Since 10 does not satisfy, the only number we couldve come from was 10
    # 1010 -> true -> 1011 . Since 1011 does satisfy, we could only come from 1010
    # 1000 -> false -> 1000
    #
    #
    #
    # acc = acc + 5 if acc < 1000
    # 1000 -> false -> 1000 (false)
    # 999 -> true -> 1004 (false) # since 1000 (after) does not satisfy, we need to check if 1000-1 does satisfy, if it does, then dfs it. In any case, dfs 1000 too
    # 1004 -> true -> 1004 (false) # since 1000 (after) does not satisfy, we need to check if 1000-1 does satisfy, if it does, then dfs it. In any case, dfs 1000 too
    # 10 -> true -> 11 (true) since 11 does satisfy, need to check if 11-1 also satisfies

    # acc = acc - 5 if acc < 1000
    # no way to get 2026 from this other than starting with 2026..., doesn't really help our dfs solution with seen tho
    # if we can only decrease and the condition is a <, then applying it cannot flip the condition

    # maybe group current nums by whether they satisfy or not... can use the fact that if one satisfies it then u know that everything below will satisfy too? good when using ranges, can just split the range at the boundary

    # 25 -> false -> 25 -> true -> 26
    # 26 -> false -> 26 -> false -> 26
    # + 1000
    # + 1 if > 1000
    # + 1 if < 26
    # 26
    # 259660000 too low pt2
    # 2092202000000 probably too low
    #
    #
    #
    # 1000 -> false -> 1000 (false)
    # 999 -> true -> 1004 (false) # since 1000 (after) does not satisfy, we need to check if 1000-1 does satisfy, if it does, then dfs it. In any case, dfs 1000 too
    # 1004 -> true -> 1004 (false) # since 1000 (after) does not satisfy, we need to check if 1000-1 does satisfy, if it does, then dfs it. In any case, dfs 1000 too
    # 10 -> true -> 11 (true) since 11 does satisfy, need to check if 11-1 also satisfies


# 2380 -> true,2385 -> false,2385 -> 2026
# 2381 -> true,2384 -> false,2384 -> 2025
# 2384 -> false,2384 -> true,2385 -> 2026
# 2385 -> false,2385 -> false,2385 -> 2026
#
# acc = 4765 - acc if acc < 2382
# acc = 4769 - acc if acc < 2385
# acc = acc + -359
#
# 2026 -> 2385 -> false, 2385 or 2384, both are not < 2382, so shift ends of the range by applying (4765-acc)
# in input a lot of the time the condition variable*2 is one off of the variable to adjust acc by..
    # acc = acc - 5 if acc < 1000

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day11.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
