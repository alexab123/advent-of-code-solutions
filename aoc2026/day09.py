import sys
sys.setrecursionlimit(10000)
def solve(data):

    part1 = part2 = 0
    lines = [list(line) for line in data.splitlines()]
    damaged_traces = set()
    traces = {}
    obstructions = set()
    def vis(traces, target):
        for r in range(len(lines)):
            for c in range(len(lines[0])):
                if (r,c) in obstructions:
                    lines[r][c] = "#"
                elif (r,c) in traces:
                    if (r,c) == target:
                         lines[r][c] = f"\033[91m{traces[(r,c)]}\033[0m"
                    else:
                        lines[r][c] = traces[(r, c)]
                elif (r,c) in damaged_traces:
                    lines[r][c] = "."
        for l in lines:
            print("".join(l))

    def get_adjs(trace, pos):
        r,c = pos
        match trace:
            case "F":
                yield (r+1,c)
                yield (r,c+1)
            case "L":
                yield (r-1,c)
                yield (r,c+1)
            case "J":
                yield (r-1,c)
                yield (r,c-1)
            case "7":
                yield (r+1,c)
                yield (r,c-1)
            case "|":
                yield (r+1,c)
                yield (r-1,c)
            case "-":
                yield (r,c+1)
                yield (r,c-1)
    def possibilities(d):
        if d == (1,0):
            yield "F"
            yield "7"
            yield "|"
        if d == (-1,0):
            yield "L"
            yield "J"
            yield "|"
        if d == (0,1):
            yield "F"
            yield "L"
            yield "-"
        if d == (0,-1):
            yield "J"
            yield "7"
            yield "-"
    def get_trace(adj1, adj2):
        if sorted([adj1,adj2]) == sorted([(1,0), (0,1)]):
            return "F"
        if sorted([adj1,adj2]) == sorted([(-1,0), (0,1)]):
            return "L"
        if sorted([adj1,adj2]) == sorted([(-1,0), (0,-1)]):
            return "J"
        if sorted([adj1,adj2]) == sorted([(1,0), (0,-1)]):
            return "7"
        if sorted([adj1,adj2]) == sorted([(1,0), (-1,0)]):
            return "|"
        if sorted([adj1,adj2]) == sorted([(0,1), (0,-1)]):
            return "-"
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            e = lines[r][c]
            if e == ".":
                damaged_traces.add((r,c))
            elif e == "#":
                obstructions.add((r,c))
            else:
                traces[(r,c)] = e
    changed = True
    while changed:
        changed = False
        for r, c in damaged_traces.copy():
            damaged_trace_adjs = set()
            trace_adjs = set()

            for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
                ar = r+dr
                ac = c+dc
                if (ar, ac) in damaged_traces:
                    damaged_trace_adjs.add((dr, dc))
                elif (ar, ac) in traces:
                    if (r,c) in get_adjs(traces[(ar,ac)],(ar,ac)):
                        trace_adjs.add((dr, dc))


            if len(trace_adjs) == 2:

                trace = get_trace(*trace_adjs)
                changed = True
                traces[(r, c)] = trace
                damaged_traces.remove((r, c))
            elif  (len(trace_adjs) == 1 and len(damaged_trace_adjs) == 1):
                trace = get_trace(*trace_adjs, *damaged_trace_adjs)
                changed = True
                traces[(r, c)] = trace
                damaged_traces.remove((r, c))
            elif len(damaged_trace_adjs) == 2 and len(trace_adjs) == 0:
                trace = get_trace(*damaged_trace_adjs)
                changed = True
                traces[(r, c)] = trace
                damaged_traces.remove((r, c))



    microseconds = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    for (r,c),trace in traces.items():
        part1 += microseconds[trace] * (1 + r + 1000*c)
    def dfs(curr, traces, seen):
        seen.add(curr)
        r,c = curr
        trace = traces[curr]
        ans = [traces]
        if len(traces) % 100 == 0:
            print(len(traces))
        # if curr == (2,3) and len(seen) == 6:
        #     print(curr, traces[curr], "seen:", len(seen))
        #     vis(traces, curr)
        for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
            adj = (r+dr,c+dc)

            # if we go into somethiing but it doesnt go into us OR if we dont go into something and it goes into us
            #
            # if something doesnt go into us but we go into it
            if adj in traces and (r,c) not in get_adjs(traces[adj], adj) and adj in get_adjs(trace, curr):# if we dont go into an adj but the adj goes go into us then its invalid path
                # if curr == (2,3) and len(seen) == 6:
                #     print(adj)
                #     print(*get_adjs(traces[adj], adj), traces[adj])
                #     print("RET")
                #     print()

                return {}
            if adj in traces and (r,c) in get_adjs(traces[adj], adj) and adj not in get_adjs(trace, curr):# if we dont go into an adj but the adj goes go into us then its invalid path
                # if curr == (2,3) and len(seen) == 6:
                #     print(adj)
                #     print(*get_adjs(traces[adj], adj), traces[adj])
                #     print("RET")
                #     print()

                return {}

        for adj in get_adjs(trace, curr):

            if adj in seen: # only check one adj, the one we havent seen
                continue


            if adj in damaged_traces: # If the one next to us is a damaged trace, try placing everything there that connects to us
                for possibility in possibilities((r-adj[0], c-adj[1])):
                    new_traces = traces.copy()
                    new_traces[adj] = possibility
                    ans.append(dfs(adj, new_traces, seen.copy()))
            elif adj in traces:
                if (r,c) in get_adjs(traces[adj], adj): # If the one next to us is a trace and it connects to us, then go to it

                    ans.append(dfs(adj, traces.copy(), seen.copy()))
                else: # if it doesn't connect to us then this path is invalid
                    return {}
        # if len(traces) == 34 and traces[(2,1)] == "J":
        #     print("MAX")
        #     vis(traces, curr)
        #     print(validate((0,0), traces))
        #     print()
        m = 0
        ma = {}
        for a in ans:
            if validate((0,0), a) and len(a) > m:
                m = len(a)
                ma = a
        return ma

    def validate(s, traces):
        q = [s]
        seen = set(q)
        while q:
            curr = q.pop(0)
            if curr not in traces:
                return False
            for adj in get_adjs(traces[curr], curr):
                if adj in seen:
                    continue

                q.append(adj)
                seen.add(adj)

        return len(seen) == len(traces)

   # print(len(traces))
    traces = (dfs((0,0), traces, set()))
    print(len(traces))
    #vis(traces)
    for (r,c),trace in traces.items():
        part2 += microseconds[trace] * (1 + r + 1000*c)
    # F-7#F7
    # L7|FJ|
    # FJLJFJ
    # L7F7L7
    # FJ|L7|
    # L-J#LJ
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day09.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
