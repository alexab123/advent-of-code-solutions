import importlib
from os import sep
from pathlib import Path
from time import perf_counter

total_time = 0
total_days = 0
year = input("Year:\n")
days = int(input("Run through day:\n"))
print()

for day in (map(str, range(1, days + 1))):

    if len(day) == 1:
        day = "0" + day

    try:
        module = importlib.import_module(f"aoc{year}.day{day}")
        data = (Path(f"aoc{year}{sep}inputs{sep}day{day}.txt").read_text().strip())
        start = perf_counter()
        part1, part2 = module.solve(data)
        end = perf_counter()
        total_time += end - start
        print(
            f"Day {day:02}: "
            f"Part 1: {part1:<25} "
            f"Part 2: {part2:<25} "
            f"Time: {(end - start)*1000:8.2f} ms "
            f"Accumulated: {total_time*1000:8.2f} ms"
        )

    except ModuleNotFoundError:
        print(f"day{day}.py not found")

    except AttributeError:
        print(f"day{day}.py does not have function 'solve'")
