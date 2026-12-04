def solve(data):
    from itertools import product

    part1 = part2 = 0
    lines = data.split("\n")

    def check_barcodeold(barcode, instr):
        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue
            if barcode[i] != instr[i % len(instr)]:
                return False
        return True

    def check_barcode(barcode):
        for size in range(1, len(barcode)+1):
            broke = False
            for i in range(len(barcode)):
                if barcode[i] == "?":
                    continue
                for j in range(i, len(barcode), size):
                    print(barcode[i], barcode[j])
                    if barcode[i] != barcode[j] and barcode[j] != "?":
                        broke = True
                        break
                if broke:
                    break
            if not broke:
                return size

    colors = "roygbv"
    seen = set()
    for barcode in lines:
        found = False
        for i in range(1, len(barcode)+1):
            for p in product(colors, repeat=i):
                if check_barcodeold(barcode, "".join(p)):
                    seen.add(barcode)
                    part1 += len(p)
                    found = True
                    break
            if found:
                break
    #print(len(seen), len(lines))


    # has to be lcm? of the spaces between diff letters
    # spaces between different letters fix what the length can be

    barcode = data
    for i in range(1, len(barcode)+1):
        for p in product(colors, repeat=i):
            if check_barcode(barcode, "".join(p)):
                seen.add(barcode)
                part1 += len(p)
                found = True
                break

    # 6126 wrong
    # 6613 wrong
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day04.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
