def solve(data):
    from z3 import Real, Solver

    vars = {}
    def add_var(node):
        vars[node] = (Real(f"{node}_r"), Real(f"{node}_c"))
        return vars[node]
    solver = Solver()

    for line in data.splitlines():
        if " is at " in line:
            src, pos = line.split(" is at ")
            r, c = map(int, pos.split(","))
            src_r, src_c = add_var(src)
            solver.add(src_r == r, src_c == c)
        elif " from " in line:
            src, rest = line.split(" is ")
            d, dst = rest.split(" from ")
            dr, dc = map(int, d.split(","))
            src_r, src_c = add_var(src)
            dst_r, dst_c = add_var(dst)
            solver.add(src_r == dst_r + dr)
            solver.add(src_c == dst_c + dc)
        else:
            src, rest = line.split(" is between ")
            dst1, dst2 = rest.split(" and ")
            src_r, src_c = add_var(src)
            dst1_r, dst1_c = add_var(dst1)
            dst2_r, dst2_c = add_var(dst2)
            solver.add(src_r == (dst1_r + dst2_r)/2)
            solver.add(src_c == (dst1_c + dst2_c)/2)

    solver.check()
    model = solver.model()

    shovel = tuple(model.eval(v) for v in vars["SHOVEL"])
    part1 = f"{shovel[0]},{shovel[1]}"

    x = tuple(model.eval(v) for v in vars["X"])
    part2 = f"{x[0]},{x[1]}"

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day07.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
