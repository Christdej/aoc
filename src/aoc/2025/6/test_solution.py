import os

import pytest
from solution import first_task, second_task


def test_first_task():
    input_file = os.path.join(os.path.dirname(__file__), "example.txt")
    input_data = list(open(input_file, "r"))
    result = first_task(input_data)
    assert result == 4277556


def test_second_task():
    input_file = os.path.join(os.path.dirname(__file__), "example.txt")
    input_data = list(open(input_file, "r"))
    result = second_task(input_data)
    assert result == 3263827
