def solve(data):
    def get_distance(data):
        dist = 0
        pattern = "roygbv"
        for instr in data:
            dist += 1
            while pattern[dist%len(pattern)] != instr:
                dist += 1
        return dist

    part1 = get_distance(data)

    data = sorted(data, key=lambda x: "oygbvr".index(x), reverse=True)
    part2 = get_distance(data)

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day02.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
