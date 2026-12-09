def solve(data):
    part1 = part2 = 0
    lines = [list(line) for line in data.splitlines()]
    print(lines)
    damaged_traces = set()
    traces = {}
    obstructions = set()
    def vis():
        for r in range(len(lines)):
            for c in range(len(lines[0])):
                if (r,c) in damaged_traces:
                    lines[r][c] = "."
                elif (r,c) in obstructions:
                    lines[r][c] = "#"
                elif (r,c) in traces:
                    lines[r][c] = traces[(r, c)]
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
                if (r,c) == (0,1):
                    vis()

                changed = True
                traces[(r, c)] = trace
                damaged_traces.remove((r, c))
                if (r,c) == (0,1):
                    print(trace, damaged_trace_adjs)
                    vis()


    vis()
    microseconds = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    for (r,c),trace in traces.items():
        part1 += microseconds[trace] * (1 + r + 1000*c)
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day09.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
