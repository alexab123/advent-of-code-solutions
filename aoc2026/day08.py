def solve(data):
    from math import isqrt
    seed, start, length = (line.split(": ")[1] for line in data.splitlines())
    start = int(start)
    length = int(length)
    def char_at(i, seed):
        if i < len(seed):
            return seed[i]
        k = i - len(seed)
        n = (1+isqrt(8*k+1))// 2
        offset = k-n*(n-1)//2
        return char_at(2*n-2-offset, seed)
    def password(seed, start, length):
        return "".join(char_at(i, seed) for i in range(start-1, start-1+length))
    part1 = password(seed, start, length)
    part2 = password(seed, start + 100000000000000, length)
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day08.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
