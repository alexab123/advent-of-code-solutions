def solve(data):
    part1 = part2 = 0
    lines = data.splitlines()
    instructions = []
    from functools import cache, lru_cache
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

    def dfs(acc, lines):
        if len(lines) == 0:
            return {acc}
        line = lines[0]
        ans = set()
        after_acc = acc
        before_acc = acc
        if line[1] == "+":
            before_acc -= int(line[2]) # minus since we are going in reverse
        else:
            before_acc = int(line[0]) - before_acc
        if len(line) == 3:
            ans.update(dfs(before_acc, lines[1:]))
        else:
            cond = (line[-2], int(line[-1]))
            after_satisfies = condition_satisfied(after_acc, cond)
            before_satisfies = condition_satisfied(before_acc, cond)
            if after_satisfies == False:
                ans.update(dfs(after_acc, lines[1:]))
                if before_satisfies:
                    ans.update(dfs(before_acc, lines[1:]))
            else:
                ans.update(dfs(before_acc, lines[1:]))
        return ans


        # acc = acc + 1 if acc < 1000
        # 1000 -> false -> 1000 (false)
        # 999 -> true -> 1000 (false) # since 1000 (after) does not satisfy, we need to check if 1000-1 does satisfy, if it does, then dfs it. In any case, dfs 1000 too
        # 10 -> true -> 11 (true) since 11 does satisfy, need to check if 11-1 also satisfies

        # only special case is if it doesnt satisfy after, because then we defintely coudlve come from what it is after, but also couldve came from prev_acc if it does satisfy

        # can never go from false to true since it wouldnt change
        # can go from true to true or false, can go from false to false. so if we are false, we need to check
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
    part2 = set()
    part2 = len(dfs(target, tuple(map(tuple, lines[::-1]))))

    # 10 -> false -> 10 . Since 10 does not satisfy, the only number we couldve come from was 10
    # 1010 -> true -> 1011 . Since 1011 does satisfy, we could only come from 1010
    # 1000 -> false -> 1000
    #

    # 25 -> false -> 25 -> true -> 26
    # 26 -> false -> 26 -> false -> 26
    # + 1000
    # + 1 if > 1000
    # + 1 if < 26
    # 26
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day11.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
