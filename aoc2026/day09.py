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
                    if (r,c) == target:
                         lines[r][c] = f"\033[91m.\033[0m"
                    else:
                        lines[r][c] = "."
        for l in lines:
            print("".join(l))
        print()
    microseconds = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    def print_time(traces):
        a = 0
        for (r,c),trace in traces.items():
            a += microseconds[trace] * (1 + r + 1000*c)
        return a

    def get_adjs(trace, pos):
        r,c = pos
        if trace == "F":
            return (r+1,c), (r,c+1)
        if trace == "L":
            return (r-1,c), (r,c+1)
        if trace == "J":
            return (r-1,c), (r,c-1)
        if trace == "7":
            return (r+1,c), (r,c-1)
        if trace == "|":
            return (r+1,c), (r-1,c)
        else: #trace == "-":
            return (r,c+1), (r,c-1)

    def possibilities(d):
        if d == (1,0):
            return "|", "F", "7"
        if d == (-1,0):
            return "|", "L", "J"
        if d == (0,1):
            return "-", "F", "L"
        else: #d == (0,-1):
            return "-", "J", "7"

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
    def deduce(traces, damaged_traces):
        changed = True
        while changed:
            changed = False
            for r, c in damaged_traces.copy():
                trace = deduce_damaged((r,c), traces, damaged_traces)
                if trace != None:
                    changed = True
                    traces[(r,c)] = trace
                    damaged_traces.remove((r,c))
        return traces, damaged_traces

    def deduce_damaged(pos, traces, damaged_traces):
        damaged_trace_adjs = set()
        trace_adjs = set()
        r,c = pos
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
            return trace
        elif (len(trace_adjs) + len(damaged_trace_adjs)) == 2:
            trace = get_trace(*trace_adjs, *damaged_trace_adjs)
            return trace
        return None

    def deduce_damaged_part2(pos, traces, damaged_traces): #returns the possibilities
        damaged_trace_adjs = set()
        trace_adjs = set()
        r,c = pos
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
            yield trace
        elif (len(trace_adjs) + len(damaged_trace_adjs)) == 2:
            trace = get_trace(*trace_adjs, *damaged_trace_adjs)
            return trace
        return None


    def has_small_cycle(traces, start, target_size):
        q = [(start, None)]
        seen = set()
        seen.add(start)
        while q:
            curr, prev = q.pop(0)
            for adj in get_adjs(traces[curr], curr):
                if adj not in traces:
                    continue
                if adj in seen:
                    if adj != prev:
                        return len(seen) != target_size
                    continue
                seen.add(adj)
                q.append((adj, curr))
        return False
    def has_cycle_dfs(curr, traces, seen):
        seen.add(curr)
        for adj in get_adjs(traces[curr], curr):
            if adj not in traces:
                continue
            if adj not in seen:
                if has_cycle_dfs(adj, traces, seen):
                    return True




    #vis(traces, (0,0))
    def is_valid(traces, damaged_traces):
        damaged_traces = damaged_traces.copy()
        ins = 0
        while damaged_traces:
            start = next(iter(damaged_traces))
            damaged_traces.remove(start)
            q = [start]
            seen = set()
            while q:
                curr = q.pop(0)
                seen.add(curr)
                r,c = curr
                for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
                    adj = r+dr,c+dc
                    if adj in damaged_traces:
                        damaged_traces.remove(adj)
                        q.append(adj)
                    elif adj in traces:
                        if curr in get_adjs(traces[adj], adj):
                            # print(curr, adj, traces[adj])
                            # vis(traces, curr)
                            # print()
                            ins += 1
            if ins == 0 or ins % 2 == 1:
                return False
        return True
    #print(is_valid(traces, damaged_traces))
    print()
    def possible_traces(traces, damaged_traces): # check if every damaged trace can reach a trace that points into it
        pass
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
        if not is_valid(traces, damaged_traces): # checks if with the layout we can actually fill the whole thing by parity number of entrances to damaged traces
            #print("invalid")
            return {}
        if len(traces) % 100 == 0:
            print(len(traces))
        if len(traces) == 18000:
            vis(traces, curr)
        if len(traces) == target_size:
            return traces
        # if has_cycle(traces, curr):
        #     #print("cycle")
        #     #vis(traces, curr)
        #     return {}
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
                  ans.append(dfs(adj, traces, seen, damaged_traces))
              else:
                  return {} # if it doesnt connect to us then its invalid path

            elif adj in damaged_traces: # If the one next to us is a damaged trace, try placing everything there that connects to us
                # TRY DEDUCING, IF WE CANT DEDUCE, TRY ALL POSSIBILITIES
                #
                #
                adj_trace = deduce_damaged(adj, traces, damaged_traces)

                if adj_trace == None:
                    for possibility in possibilities((r-adj[0], c-adj[1])):
                        new_traces = traces.copy()
                        new_traces[adj] = possibility
                        new_damaged_traces = damaged_traces.copy()
                        new_damaged_traces.remove(adj)
                        ans.append(dfs(adj, new_traces, seen.copy(), new_damaged_traces))
                else:

                    traces[adj] = adj_trace
                    damaged_traces.remove(adj)
                    ans.append(dfs(adj, traces, seen.copy(), damaged_traces))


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
        # for a in ans:
        #     if len(a) == target_size and False:
        #         if print_time(a) == 668991:
        #             vis(a, curr)
        #             print()
        #vis(traces, curr)
        #print()
        #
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

    #vis(traces, (-1,0))
    #traces[(1,1)] = "-"
    #damaged_traces.remove((1,1))

    # for each spot, for each item try placing something, then deduce its neighbours, if we get a cycle we cant place that. if 2 of the 3 possibilities create cycles then place the third
    #
    def can_place_here(trace, pos, traces, damaged_traces, target_size): # checks if it would create a cycle
        # if not can_place_here_edge(trace, pos, traces, damaged_traces):
        #     #print("cant place on edge")
        #     return False

        for adj in get_adjs(trace, pos):
            if adj in traces:
                found = False
                for sel in get_adjs(traces[adj], adj):
                    if sel == pos:
                        found = True
                if not found:
                    return False
        traces = traces.copy()
        damaged_traces = damaged_traces.copy()
        traces[pos] = trace
        damaged_traces.remove(pos)

        #vis(traces, pos)
        traces, damaged_traces = deduce(traces, damaged_traces)
        #vis(traces, pos)
        cycle = has_small_cycle(traces, pos, target_size)

        if cycle and len(traces) != target_size:
            return False # cant place here bc it makes a small cycle
        return not cycle
        return True
        if len(traces) == target_size and not has_cycle:
            print("TARGET SIZE")
            return True
        vis(traces, pos)

        return not has_cycle(traces, pos)

    def can_place_here_edge(trace, pos, traces, damaged_traces): # checks if on edge cant place
        #vis(traces, pos)
        for adj in get_adjs(trace, pos):
            if adj in traces:
                if pos not in get_adjs(traces, adj):
                    return False
            elif adj in damaged_traces:
                pass
            else:
                return False
        return True

    def deduce_part2(traces, damaged_traces):
        total = 0
        p = 0
        while len(traces) != target_size:
            if len(traces) == p:
                vis(traces, (-1,0))
                break
            p = len(traces)
            print(len(traces), len(damaged_traces),target_size, total)
            #vis(traces, (-1,9))
            total += 1
            found = False
            traces, damaged_traces = deduce(traces, damaged_traces)

            #vis(traces, (0,0))
            temp = traces.copy()

            for adj in damaged_traces.copy():
                for dr, dc in (1,0), (-1,0), (0,1), (0,-1):
                    t = (adj[0] + dr, adj[1] + dc)
                    if t not in temp:
                        continue
                    if adj not in get_adjs(traces[t], t):
                        continue
                    r,c = t

                    p1,p2,p3 = possibilities((r-adj[0], c-adj[1]))
                    # if adj == (3,4):
                    #     print("asd", p1,p2,p3, t, traces[t], adj)
                    placings = [(p, can_place_here(p, adj, traces, damaged_traces, target_size)) for p in (p1,p2,p3)]
                    count = 0
                    for l in placings:
                        if l[1] == True:
                            count += 1
                    if count == 1: # only one doesnt create a short cycle, then only one is valid, so place it
                        for l in placings:
                            if l[1] == True:
                                to_place = l[0]
                                traces[adj] = to_place
                                damaged_traces.remove(adj)
                                #print(placings)
                                #vis(traces, adj)
                                #print()
                                found = True
                    if found:
                        break
                if found:
                    break

        return traces, damaged_traces

    #print()
    #vis(traces, (-1,0))
    #traces, damaged_traces = deduce(traces, damaged_traces)
    #vis(traces, (-1,0))
    traces, damaged_traces = deduce(traces, damaged_traces)
    part1 = print_time(traces)
    #vis(traces, (3,4))
    traces, damaged_traces = deduce_part2(traces, damaged_traces)
    #print("ADS")
    #print(can_place_here("L", (3,4), traces, damaged_traces, target_size))
    #print("asdlkj")

    #print(can_place_here("-", (3,4), traces, damaged_traces, target_size))
    #print(can_place_here("-", (3,4), traces, damaged_traces, target_size))
    part2 = print_time(traces)
    #vis(traces, (-1,0))
    #print(has_small_cycle(traces, (0,0), target_size))
    # F-7#F7
    # L7|FJ|
    # FJLJFJ
    # L7F7L7
    # FJ|L7|
    # L-J#LJ
    #traces = (dfs((0,0), traces, set(), damaged_traces))
    # 7948364570 too low
    # 7948414618 too low
    # 8430311470 too low
    # # 8651487363
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day09.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
