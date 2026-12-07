import math
import os
import time
from itertools import combinations

import numpy as np


def distance_between_points(p1: list[int, int, int], p2: list[int, int, int]) -> float:
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2)


def first_task(input_data: list[str], n=1000, n_largest=3):
    input_data = [line.split(",") for line in input_data]
    input_data = [list(map(int, line)) for line in input_data]
    l = len(input_data)
    print("Length of input data:", l)

    combinations_with_indexes = []
    for i in range(l):
        for j in range(i + 1, l):
            combinations_with_indexes.append(
                {
                    "indexes": (i, j),
                    "coordinates": (input_data[i], input_data[j]),
                    "distance": distance_between_points(input_data[i], input_data[j]),
                }
            )

    distances = np.zeros((l, l))
    for i in range(l):
        for j in range(i + 1, l):
            dist = distance_between_points(input_data[i], input_data[j])
            distances[i][j] = dist
            distances[j][i] = dist
    combinations_with_indexes = sorted(
        combinations_with_indexes, key=lambda x: x["distance"], reverse=False
    )
    # print(combinations_with_indexes)
    circuits = {}
    for i in range(n):
        combo = combinations_with_indexes[i]
        start = combo["indexes"][0]
        end = combo["indexes"][1]
        print("Start:", start, "End:", end)
        if end in circuits:
            circuits[end] += [start]
        else:
            circuits[end] = [start]
        if start in circuits:
            circuits[start] += [end]
        else:
            circuits[start] = [end]
    print("Circuits:", circuits)
    unique_nodes = {node for *nodes, _ in circuits.items() for node in nodes}
    num_nodes = len(unique_nodes)
    print("Number of unique nodes in circuits:", num_nodes)
    return None


def second_task(input_data: list[str]):
    return None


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
    run_day()
    run_day()
