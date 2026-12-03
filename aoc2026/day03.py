def solve(data):
    lines = data.split("\n")
    trees = set()
    part1 = part2 = 0
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            if lines[r][c] == "#":
                trees.add(r+c*1j)
    for a in trees:
        for b in trees:
            if b.real <= a.real or b.imag < a.imag: # Skip if b is in the same row or above a, or if b is to the left of a (exactly one has to be <= and exactly one has to be <)
                continue
            r1, c1 = a.real, a.imag
            r2, c2 = b.real, b.imag
            if abs(r1-r2) == abs(c1-c2) and (r1+c2*1j) in trees and (r2+c1*1j) in trees:
                part1 += 1
            center = (a + b) / 2
            diff = (a - b) / 2
            rotated = diff * 1j
            c = center - rotated
            d = center + rotated
            if c in trees and d in trees:
                part2 += 1
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day03.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
