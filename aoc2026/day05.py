def solve(data):
    buttons = data.replace("[","").replace("]","").split(" ")
    def press_button(num, button):
        if button == "bksp":
            result = num[:-1] if len(num) > 1 else "0"
        elif button == 'oct':
            result = oct(int(num))[2:]
        elif "->" in button:
            a, b = button.split("->")
            result = num.replace(a, b)
        elif "*" in button:
            result = str(int(num)*int(button[1:]))
        elif "/" in button:
            result = str(int(num)//int(button[1:]))
        else:
            result = button if num == "0" else num + button
        return num if len(result) > 4 else result
    q = ["0"]
    presses = {"0": 0}
    while q:
        curr = q.pop(0)
        for button in buttons:
            adj = press_button(curr, button)
            if adj not in presses:
                q.append(adj)
                presses[adj] = presses[curr] + 1
    part1 = sum(int(num) for num in presses if presses[num] <= 3)
    part2 = sum(map(int, presses))
    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import perf_counter
    data = (Path(__file__).parent/"inputs"/"day05.txt").read_text().strip()
    start = perf_counter()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(perf_counter() - start)*1000:.2f} ms")
