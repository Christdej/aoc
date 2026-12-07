import math
import os
import time

import numpy as np


def first_task(input_data: list[str]):
    start = 50
    zero_counter = 0
    for line in input_data:
        rot = line[0]
        dist = int(line[1:])
        if rot == "L":
            start = (start - dist) % 100
        elif rot == "R":
            start = (start + dist) % 100
        if start == 0:
            zero_counter += 1
        # print("Start:", start)
    return zero_counter


def second_task(input_data: list[str]):
    start = 50
    count = 0
    for i in input_data:
        if i[0] == "R":
            i_new = int(i[1:])
            start = start + i_new
            count = count + int(start / 100)
            start = start % 100
        else:
            i_new = int(i[1:])
            old = start
            start = start - i_new
            if start == 0:
                count = count + 1
            if start < 0:
                if old != 0:
                    count = count + 1
                count = count + int((i_new - old) / 100)
                start = start % 100

    print("start_end=", start)
    print("count_end=", count)
    return count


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
