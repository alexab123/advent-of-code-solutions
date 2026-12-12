def solve(data):
    lines = data.splitlines()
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

    def apply_line_reverse(line, r):
        s,e = r
        if line[1] == "+":
            s -= int(line[2]) # minus since we are going in reverse
            e -= int(line[2]) # minus since we are going in reverse
        else:
            s = int(line[0]) - s + 1
            e = int(line[0]) - e + 1
        return (min(s,e), max(s,e))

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
    def combine_ranges(r1, r2):
        s1,e1 = r1
        s2,e2 = r2
        return (min(s1,s2), max(e1,e2))
    def condition_satisfied(acc, cond):
        if cond[0] == "<":
            return (acc < cond[1])
        else:
            return (acc > cond[1])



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

    plines = lines.copy()
    target = 2026
    part1 = p1(target, plines.copy())
    for i in range(len(lines)):
        line = lines[i]
        line = line[6:].split(" ")
        lines[i] = line
    ints = {(target,target+1)}
    for line in lines[::-1]:
        new_ints = set()
        for r in ints:
            new_ints.update(preimage(r, line))
        ints = merge(new_ints)
    part2 = 0
    for r in ints:
        s,e = r
        part2 += e-s

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day11.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
