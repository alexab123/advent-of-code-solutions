def solve(data):
    part1 = part2 = 0



    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day09.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
