import math
import os
import time

import numpy as np


def squash_ranges(idranges):
    for i, range in enumerate(idranges):
        for j, other_range in enumerate(idranges):
            if i != j:
                if (
                    (range[0] <= other_range[0] <= range[1])
                    or (range[0] <= other_range[1] <= range[1])
                    or (other_range[0] <= range[0] <= other_range[1])
                    or (other_range[0] <= range[1] <= other_range[1])
                ):
                    new_range = (
                        min(range[0], other_range[0]),
                        max(range[1], other_range[1]),
                    )
                    idranges.pop(max(i, j))
                    idranges.pop(min(i, j))
                    idranges.append(new_range)
                    return squash_ranges(idranges)


def first_task(input_data: list[str]):
    idranges = []
    ids = []
    change = False
    for line in input_data:
        if line == "":
            change = True
            continue
        if change:
            ids.append(int(line))
        else:
            idranges.append(tuple(map(int, line.split("-"))))
    c = 0
    squash_ranges(idranges)
    for id in ids:
        for i, idrange in enumerate(idranges):
            if id >= idrange[0] and id <= idrange[1]:
                c += 1
    return c


def second_task(input_data: list[str]):
    idranges = []
    # ids = []
    change = False
    for line in input_data:
        if line == "":
            change = True
            continue
        if change:
            # ids.append(int(line))
            continue
        else:
            idranges.append(tuple(map(int, line.split("-"))))
    c = 0
    squash_ranges(idranges)
    for ids in idranges:
        c += ids[1] - ids[0] + 1
    return c


def run_day():
    input_file = os.path.join(os.path.dirname(__file__), "input.txt")
    input_data = list(map(lambda line: line.strip(), open(input_file, "r")))

    t_start = time.time()
    first_answer = first_task(input_data)
    t_end = time.time()
    first_time = round(t_end - t_start, 2)
    if first_answer is not None:
        # Create part1
        filename = os.path.join(os.path.dirname(__file__), "part1.txt")
        with open(filename, "w") as file:
            file.write(str(first_answer))

    print("#############################")
    print("The answer to the 1st task is")
    print(first_answer, f"in {first_time} seconds")

    t_start = time.time()
    second_answer = second_task(input_data)
    t_end = time.time()
    second_time = round(t_end - t_start, 3)
    if second_answer is not None:
        # Create part2
        filename = os.path.join(os.path.dirname(__file__), "part2.txt")
        with open(filename, "w") as file:
            file.write(str(second_answer))

    print()
    print("The answer to the 2nd task is")
    print(second_answer, f"in {second_time} seconds")
    print("#############################")


if __name__ == "__main__":
    run_day()
