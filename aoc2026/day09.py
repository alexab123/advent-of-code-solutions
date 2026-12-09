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
    microseconds = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    def print_time(traces):
        a = 0
        for (r,c),trace in traces.items():
            a += microseconds[trace] * (1 + r + 1000*c)
        return a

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
    target_size = len(traces)+len(damaged_traces)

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
            elif (len(trace_adjs) == 1 and len(damaged_trace_adjs) == 1):
                trace = get_trace(*trace_adjs, *damaged_trace_adjs)
                changed = True
                traces[(r, c)] = trace
                damaged_traces.remove((r, c))
            elif len(damaged_trace_adjs) == 2 and len(trace_adjs) == 0:
                trace = get_trace(*damaged_trace_adjs)
                changed = True
                traces[(r, c)] = trace
                damaged_traces.remove((r, c))

    vis(traces, (0,0))
    print()
    for (r,c),trace in traces.items():
        part1 += microseconds[trace] * (1 + r + 1000*c)
    def dfs(curr, traces, seen, damaged_traces):
        # if len(traces) == target_size:
        #     vis(traces, curr)
        #     print()
        seen.add(curr)
        r,c = curr
        trace = traces[curr]
        ans = [traces]
        if len(traces) % 100 == 0:
            print(len(traces))

        # vis(traces, curr)
        # print()
        for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
            adj = (r+dr,c+dc)

            # if we go into somethiing but it doesnt go into us OR if we dont go into something and it goes into us
            #
            # if something doesnt go into us but we go into it
            # if adj in traces and (r,c) not in get_adjs(traces[adj], adj) and adj in get_adjs(trace, curr):# if we dont go into an adj but the adj goes go into us then its invalid path
            #     # if curr == (2,3) and len(seen) == 6:
            #     #     print(adj)
            #     #     print(*get_adjs(traces[adj], adj), traces[adj])
            #     #     print("RET")
            #     #     print()
            #     return {}
            if adj in traces and (r,c) in get_adjs(traces[adj], adj) and adj not in get_adjs(trace, curr):# if we dont go into an adj but the adj goes go into us then its invalid path
                # if curr == (2,3) and len(seen) == 6:
                #     print(adj)
                #     print(*get_adjs(traces[adj], adj), traces[adj])
                #     print("RET")
                #     print()
                return {}
        co = False
        for adj in get_adjs(trace, curr):

            if adj in seen: # only check one adj, the one we havent seen

                co = True
                continue
            # if co:
            #     print("ASD", trace, curr, adj, *get_adjs(trace, curr))
            #     print(list(adj in seen for adj in get_adjs(trace, curr)))

            if adj in traces:
              if (r,c) in get_adjs(traces[adj], adj): # If the one next to us is a trace and it connects to us, then go to it
                  ans.append(dfs(adj, traces, seen.copy(), damaged_traces))
              else:
                  return traces
            elif adj in damaged_traces: # If the one next to us is a damaged trace, try placing everything there that connects to us
                for possibility in possibilities((r-adj[0], c-adj[1])):
                    new_traces = traces.copy()
                    new_traces[adj] = possibility
                    new_damaged_traces = damaged_traces.copy()
                    new_damaged_traces.remove(adj)
                    ans.append(dfs(adj, new_traces, seen.copy(), new_damaged_traces))



        # if len(traces) == 34 and traces[(2,1)] == "J":
        #     print("MAX")
        #     vis(traces, curr)
        #     print(validate((0,0), traces))
        #     print()
        m = 0
        ma = {}
        c = 0
                # print(a)
                # print(len(a))
                # print("MAX")
                # vis(a, (0,0))
                # print()
        for a in ans:
            if len(a) == target_size and False:
                if print_time(a) == 668991:
                    vis(a, curr)
                    print()

        return max(ans,key=len)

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
    traces = (dfs((0,0), traces, set(), damaged_traces))
    print(len(traces))

    part1 = print_time(traces)
    # F-7#F7
    # L7|FJ|
    # FJLJFJ
    # L7F7L7
    # FJ|L7|
    # L-J#LJ
    # 7948364570 too low
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day09.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
