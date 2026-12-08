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
                # i.e., only search for diagonals that go down and to the right (inclusive of directly down, exclusive of directly right)
                continue
            center = (a + b) / 2
            diag = (a - b) / 2
            rotated = diag * 1j
            c = center - rotated
            d = center + rotated
            if c in trees and d in trees:
                part1 += diag.real == diag.imag # The square is axis aligned if the diagonal has equal row and column displacement
                part2 += 1
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day03.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
