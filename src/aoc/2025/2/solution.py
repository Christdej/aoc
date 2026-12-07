import math
import os
import time

import numpy as np


def first_task(input_data: list[str]):
    idranges = input_data[0].split(",")
    count = 0
    for idrange in idranges:
        start, end = idrange.split("-")
        start = int(start)
        end = int(end)
        for i in range(start, end + 1):
            temp = str(i)
            if len(temp) % 2 != 0:
                continue
            q, r = divmod(len(temp), 2)
            temp_start, temp_end = temp[: q + r], temp[q + r :]
            if temp_start == temp_end:
                count += int(temp)

    return count


def check_str(s: str, chunk_size: int):
    strs = [s[i : i + chunk_size] for i in range(0, len(s), chunk_size)]
    # print("strs: ", strs)
    if all(x == strs[0] for x in strs):
        # print("Chunk size ", chunk_size)
        return True
    return False


from functools import reduce


def factors(n):
    l = list(
        set(
            reduce(
                list.__add__,
                ([i, n // i] for i in range(1, int(n**0.5) + 1) if n % i == 0),
            )
        )
    )
    l.sort()
    return l


def second_task(input_data: list[str]):
    idranges = input_data[0].split(",")
    count = 0
    for idrange in idranges:
        start, end = idrange.split("-")
        start = int(start)
        end = int(end)
        for i in range(start, end + 1):
            temp = str(i)
            l = len(temp)
            chunk_sizes = factors(l)
            # print("chunk_sizes: ", chunk_sizes)
            for chunk_size in chunk_sizes[:-1]:
                if check_str(temp, chunk_size):
                    count += int(temp)
                    # print("Found: ", temp)
                    break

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
