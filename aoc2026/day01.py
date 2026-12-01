def solve(data):
    from collections import Counter
    from math import prod
    lines = list(map(int, data.split("\n")))
    counts = Counter(lines)
    sorted_ids = sorted(counts.keys(), key=lambda id: counts[id])
    part1 = prod(sorted_ids[-3:])
    part2 = prod(sorted_ids[:3])
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day01.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}")
    print(f"Time Taken: {(time() - start)*1000:.2f} ms")
