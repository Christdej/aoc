import math
import os
import time

import numpy as np

from aoc.util import chunker, create_graph


def first_task(input_data: list[str]):
    beams = [0] * len(input_data[0])
    for i, c in enumerate(input_data[0]):
        if c == "S":
            beams[i] = 1
            break
    count = 0
    for line in chunker(input_data[2:], 2):
        splitters = []
        for i, c in enumerate(line[0]):
            if c == "^":
                splitters.append(i)
        for splitter in splitters:
            if beams[splitter] == 1:
                beams[splitter - 1] = 1
                beams[splitter + 1] = 1
                beams[splitter] = 0
                count += 1
        pass
    return count


def second_task(input_data: list[str]):
    beams = [[0 for _ in row] for row in input_data]
    # print("Beams init: ", beams)
    for i, line in enumerate(input_data):
        for j, c in enumerate(line):
            if c == "S":
                beams[i][j] = 1
            if c == "^":
                beams[i][j - 1] += beams[i - 1][j]
                beams[i][j + 1] += beams[i - 1][j] + beams[i - 1][j + 1]
            else:
                beams[i][j] = max(beams[max(i - 1, 0)][j], beams[i][j])
            # print("Beams at line ", i, ": ", beams[i])
    return sum([n for n in beams[-1]])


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
if __name__ == "__main__":
    run_day()
