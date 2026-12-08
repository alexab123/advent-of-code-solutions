def solve(data):
    def get_distance(waypoints):
        dist = 0
        pattern = "roygbv"
        for instr in waypoints:
            dist += 1
            while pattern[dist%len(pattern)] != instr:
                dist += 1
        return dist
    part1 = get_distance(data)
    part2 = get_distance(sorted(data, key="oygbvr".index, reverse=True))
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day02.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
