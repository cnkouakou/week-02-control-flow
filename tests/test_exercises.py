"""Self-check tests for Week 2: Control flow."""

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from exercises import (
    check_guess,
    fizzbuzz,
    grade_letter,
    multiplication_table,
)


# --- Grade calculator -------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (79, "C"),
        (70, "C"),
        (69, "D"),
        (60, "D"),
        (59, "F"),
        (0, "F"),
    ],
)
def test_grade_letter(score, expected):
    assert grade_letter(score) == expected


def test_grade_letter_rejects_scores_above_100():
    with pytest.raises(ValueError):
        grade_letter(101)


def test_grade_letter_rejects_negative_scores():
    with pytest.raises(ValueError):
        grade_letter(-1)


# --- Guessing-game helper ----------------------------------------------------

def test_check_guess_too_low():
    assert check_guess(50, 30) == "too low"


def test_check_guess_too_high():
    assert check_guess(50, 80) == "too high"


def test_check_guess_correct():
    assert check_guess(50, 50) == "correct"


def test_check_guess_off_by_one():
    assert check_guess(50, 49) == "too low"
    assert check_guess(50, 51) == "too high"


# --- FizzBuzz -----------------------------------------------------------------

def test_fizzbuzz_first_five():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]


def test_fizzbuzz_fifteen():
    result = fizzbuzz(15)
    assert len(result) == 15
    assert result[14] == "FizzBuzz"  # 15
    assert result[2] == "Fizz"       # 3
    assert result[4] == "Buzz"       # 5
    assert result[0] == "1"


def test_fizzbuzz_one():
    assert fizzbuzz(1) == ["1"]


def test_fizzbuzz_zero():
    assert fizzbuzz(0) == []


def test_fizzbuzz_all_strings():
    assert all(isinstance(item, str) for item in fizzbuzz(20))


# --- Multiplication tables -----------------------------------------------------

def test_multiplication_table_default_upto_10():
    assert multiplication_table(3) == [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]


def test_multiplication_table_custom_upto():
    assert multiplication_table(3, upto=4) == [3, 6, 9, 12]


def test_multiplication_table_of_one():
    assert multiplication_table(1, upto=5) == [1, 2, 3, 4, 5]


def test_multiplication_table_of_zero():
    assert multiplication_table(0, upto=3) == [0, 0, 0]


def test_multiplication_table_upto_one():
    assert multiplication_table(7, upto=1) == [7]
