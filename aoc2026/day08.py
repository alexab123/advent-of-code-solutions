def solve(data):
    from math import isqrt
    seed, start, length = (line.split(": ")[1] for line in data.splitlines())
    start = int(start)
    length = int(length)
    def char_at(i, seed):
        if i < len(seed):
            return seed[i]
        # The index of this character from the start of the first step (i.e. excluding the seed at the start of the string)
        k = i - len(seed)
        # The nth step in which the ith character was added.
        # Calculated by solving n(n-1)/2 <= k < n(n+1)/2 for n
        # Solve this be solving n(n-1)/2 = k and taking the floor
        n = (1+isqrt(8*k+1))//2
        # The offset from the start of the nth step that the ith character is at
        offset = k-n*(n-1)//2
        # The index in a previous step that the ith character was copied from.
        # This is correct because the nth step copies the letters from index n-1 to index 2n-1 (inclusive, exclusive),
        # as stated in the problem description. This means that the last character in this slice is at index 2n-2,
        # and since it copies them in reverse we move left by 'offset' to get the index of the character that
        # the ith character was copied from
        previous_i = 2*n-2-offset
        return char_at(previous_i, seed)
    def password(seed, start, length):
        return "".join(char_at(i, seed) for i in range(start-1, start-1+length))
    part1 = password(seed, start, length)
    part2 = password(seed, start + 100000000000000, length)
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day08.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
