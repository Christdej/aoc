import math
import os
import time

import numpy as np


def first_task(input_data: list[str]):
    total_joltage = 0
    current_highest = 0
    for bank in input_data:
        # print("Bank: ", bank)
        current_highest = 0
        for i, b1 in enumerate(bank[:-1]):
            # print("B1: ", b1)
            b2s = bank[i + 1 :]
            for b2 in b2s:
                # print("B2: ", b2)
                if int(b1 + b2) > current_highest:
                    # print("New highest: ", b1 + b2)
                    current_highest = int(b1 + b2)
        total_joltage += current_highest
    return total_joltage


import itertools


def second_task(input_data: list[str]):
    total_joltage = 0
    # current_highest = 0
    for bank in input_data:
        l = len(bank)
        jolt = ""
        start = 0
        for i in range(12):
            # current_highest = 0
            v = -1
            end = l - 12 + 1 + i
            # pos = list(range(l))
            for j in range(start, end):
                c = int(bank[j])
                if c > v:
                    v = c
                    start = j + 1
            jolt += str(v)
        total_joltage += int(jolt)
    return total_joltage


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
