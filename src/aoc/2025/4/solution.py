import math
import os
import time

import numpy as np

from aoc.util import (
    find_neighbours,
    find_neighbours_one_pos,
    get_lines_through_pos_diagonal,
    get_lines_through_pos_up_down_left_right,
)


def first_task(input_data: list[str]):
    arr = []
    for line in input_data:
        arr.append(list(line))
    nxs = find_neighbours(arr)
    c = 0
    for nx in nxs:
        if nx["value"] == "@":
            empty_spaces = 0
            empty_spaces += 8 - len(nx["neighbors"])
            empty_spaces += nx["neighbors"].count(".")
            if empty_spaces >= 5:
                c += 1
                continue

    return c


def second_task(input_data: list[str]):
    arr = []
    for line in input_data:
        arr.append(list(line))
    nxs = find_neighbours(arr)
    total_c = 0
    while True:
        c = 0
        nxs = find_neighbours(arr)
        for nx in nxs:
            if nx["value"] == "@":
                paper_positions = []
                for i, n in enumerate(nx["neighbors"]):
                    if n == "@":
                        paper_positions.append(
                            (nx["pos_neighbors"][i][0], nx["pos_neighbors"][i][1])
                        )
                if len(paper_positions) <= 3:
                    arr[nx["pos"][0]][nx["pos"][1]] = "x"
                    total_c += 1
                    c += 1
        if c == 0:
            return total_c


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
