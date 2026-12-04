def solve(data):
    barcodes = data.split("\n")
    def required_instructions(barcode):
        for size in range(1, len(barcode)+1):
            broke = False
            for i in range(len(barcode)):
                if barcode[i] == "?":
                    continue
                for j in range(i, len(barcode), size):
                    if barcode[i] != barcode[j] and barcode[j] != "?":
                        broke = True
                        break
                if broke:
                    break
            if not broke:
                return size
    part1 = sum(required_instructions(barcode) for barcode in barcodes)
    part2 = required_instructions("".join(barcodes))
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day04.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")
