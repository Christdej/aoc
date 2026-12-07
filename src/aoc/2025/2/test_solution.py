import os

import pytest
from solution import first_task, second_task


def test_first_task():
    input_file = os.path.join(os.path.dirname(__file__), "example.txt")
    input_data = list(map(lambda line: line.strip(), open(input_file, "r")))
    result = first_task(input_data)
    assert result == 1227775554


def test_second_task():
    input_file = os.path.join(os.path.dirname(__file__), "example.txt")
    input_data = list(map(lambda line: line.strip(), open(input_file, "r")))
    result = second_task(input_data)
    assert result == 4174379265
