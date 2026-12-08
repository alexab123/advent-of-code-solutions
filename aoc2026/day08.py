def solve(data):
    from math import sqrt
    part1 = part2 = 0
    seed, start, length = data.splitlines()
    seed = seed.split(" ")[1]
    start = int(start.split(" ")[2])
    length = int(length.split(" ")[2])
    def step(s, n):
        return s + s[n-1:2*n-1][::-1]
    def password(s, start, length):
        n = 1
        while len(s) < start + length:
            s = step(s, n)
            n += 1
        print(n)
        return s[start-1:start-1+length]

    part1 = password(seed, start, length)

    def solve_n(seed, start, length): # number of steps until it is long enough to have the password in it
        return int(1 + sqrt(1-2*(len(seed)-(start+length))))
    print(solve_n(seed, start, length))
    n = 1
    start = start + 100000000000
    seen = {}
    s = seed
    prev = 0
    # length of s increases by n every step
    # how many steps until s is >= start + length?
    # starts at len(seen) adds n every time
    # sum of consecutive numbers from i (inclusive) to j (inclusive) is (j-i+1)/2 * (i+j)
    # so sum of numbers starting from 1 to j is j/2 * (j+1)
    while len(s) < start + length:
        s = step(s, n)
        #print(len(s)-prev, n)
        prev = len(s)
        n += 1
        # if s[-length:] in seen:
        #     print("SEEN: ", n, seen[s[-length:]], s[-length:], len(seen))
        # else:
        #     seen[s[-length:]] = n
    #part2 = password(seed, start + 100000000000000, length)
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day08.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
