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
        print("took n:", n)
        return s[start-1:start-1+length]

    part1 = password(seed, start, length)

    def solve_n(seed, start, length): # number of steps until it is long enough to have the password in it
        return int(round(1+sqrt(1-2*(len(seed)-(start+length)))))

    # length of s increases by n every step
    # how many steps until s is >= start + length?
    # starts at len(seen) adds n every time
    # sum of consecutive numbers from i (inclusive) to j (inclusive) is (j-i+1)/2 * (i+j)
    # so sum of numbers starting from 1 to j is j/2 * (j+1)

    start = start + 100000000000000
    s = seed
    n = 1
    def length_after_nth_step(seed, n):
        return int(len(seed) + (n/2)*(n-1))
    target_n = solve_n(seed, start, length)
    while len(s) < target_n*2:
        s = step(s, n)
        #print(s[-length:])
        n += 1
    print(s)
    #print(len('abcdeacbedccaedebcaecdebca'))
    #print(len('abcdeacbedccae'))
    # we want to know the s[start-1:start-1+length] after the target_nth step... we have a string that has enough characters
    # that in the target_nth step (lets say its 12), we can take the 12 numbers from index 11 to index 23 and put them on the end
    # that will increase the length of string by 12
    print(f"len of s after {n} steps:", len(s))
    target_length = length_after_nth_step(seed, target_n)
    print(f"length after {12} steps:", target_length)
    #part2 = password(seed, start + 100000000000000, length)
    print("target_n:", target_n)
    required_length = start + length
    print("required_length:", required_length)
    diff = target_length - required_length + 1
    print("diff:", diff)
    part2 = s[target_n-2+diff:target_n-2+diff+length][::-1]
    #print(s[-target_n:][:length][::-1])
    return part1, part2
# vhfmwnctmfctvhmw wrong pt2
if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day08.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
