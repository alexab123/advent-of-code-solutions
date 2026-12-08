def solve(data):
    barcodes = data.split("\n")
    def required_instructions(barcode):
        for size in range(1, len(barcode)+1):
            if all(len(set(barcode[i::size]) - {"?"}) <= 1 for i in range(size)):
                return size
        return -1
    part1 = sum(required_instructions(barcode) for barcode in barcodes)
    part2 = required_instructions("".join(barcodes))
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day04.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
