import math
import os
import time
from functools import reduce
from operator import mul

import numpy as np


def first_task(input_data: list[str]):
    problems = []
    for line in input_data[:-1]:
        temp = list(map(int, line.split()))
        problems.append(temp)
    problems = list(map(list, zip(*problems)))
    operators = input_data[-1].split()

    tot = 0
    for i, numbers in enumerate(problems):
        if operators[i] == "+":
            tot += sum(numbers)
        elif operators[i] == "*":
            tot += reduce(mul, numbers, 1)
    return tot


def second_task(input_data: list[str]):
    problems = []
    for line in input_data[:-1]:
        problems.append(list(line))
    problems = list(map(list, zip(*problems)))
    operators = input_data[-1].split()
    tot = 0
    problems = [[x.strip() for x in problem] for problem in problems]
    problems = ["".join(x) for x in problems]
    i = 0
    temp = 0
    for problem in problems:
        op = operators[i]
        if problem == "":
            tot += temp
            temp = 0
            i += 1
            continue
        if op == "+":
            temp += int(problem)
        elif op == "*":
            if temp == 0:
                temp = 1
            temp *= int(problem)

    return tot


def run_day():
    input_file = os.path.join(os.path.dirname(__file__), "input.txt")
    input_data = list(open(input_file, "r"))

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
