def solve(data):
    part1 = part2 = 0
    buttons = data.replace("[","").replace("]","").split(" ")
    def press_button(num, button):
        result = ""
        if button == "bksp":
            result = num[:-1] if len(num) > 1 else "0"
        elif button == 'oct':
            result = oct(int(num))[2:]
        elif "->" in button:
            button = button.split("->")
            result = num.replace(button[0], button[1])
        elif "*" in button:
            result = str(int(num)*int(button[1:]))
        elif "/" in button:
            result = str(int(num)//int(button[1:]))
        else:
            result = button if num == "0" else num + button
        if len(result) > 4:
            return num
        return result

    q = [("0", 0)]
    seen = set()
    while q:
        curr, depth = q.pop(0)
        seen.add(curr)
        if depth == 3:
            continue
        for button in buttons:
            adj = press_button(curr, button)
            if adj not in seen:
                q.append((adj, depth + 1))
    part1 = sum(map(int, seen))


    q = [("0", 0)]
    seen = set()
    while q:
        curr, depth = q.pop(0)
        seen.add(curr)
        for button in buttons:
            adj = press_button(curr, button)
            if adj not in seen:
                q.append((adj, depth + 1))
    part2 = sum(map(int, seen))

    return part1, part2

if __name__ == "__main__":
    from pathlib import Path
    from time import time
    data = (Path(__file__).parent/"inputs"/"day05.txt").read_text().strip()
    start = time()
    part1, part2 = solve(data)
    print(f"Part 1: {part1}\nPart 2: {part2}\nTime Taken: {(time() - start)*1000:.2f} ms")


"""
[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0."""
