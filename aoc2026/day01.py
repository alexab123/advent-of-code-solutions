def solve(data):
    from collections import Counter
    from math import prod
    counts = Counter(map(int, data.split("\n")))
    ranked = sorted(counts.keys(), key=lambda id: counts[id])
    part1, part2 = prod(ranked[-3:]), prod(ranked[:3])
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day01.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
