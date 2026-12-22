import random
from itertools import product

import pytest

from letter_combinations_phone_pad import PhonePadError, letter_combinations

_KEYPAD = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


def _brute_force(digits):
    if not digits:
        return []
    return ["".join(p) for p in product(*(_KEYPAD[d] for d in digits))]


class TestKnownExamples:
    def test_the_classic_two_digit_example(self):
        assert letter_combinations("23") == [
            "ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf",
        ]

    def test_a_single_digit(self):
        assert letter_combinations("2") == ["a", "b", "c"]

    def test_an_empty_string_returns_an_empty_list(self):
        assert letter_combinations("") == []

    def test_the_four_letter_digit_seven(self):
        assert letter_combinations("7") == ["p", "q", "r", "s"]


class TestValidation:
    def test_a_digit_with_no_keypad_mapping_is_rejected(self):
        with pytest.raises(PhonePadError):
            letter_combinations("01")
        with pytest.raises(PhonePadError):
            letter_combinations("91")


class TestNoDuplicatesOrOmissions:
    def test_every_combination_is_unique_and_the_right_length(self):
        rng = random.Random(4)
        for _ in range(50):
            digits = "".join(rng.choice("23456789") for _ in range(rng.randint(1, 4)))
            result = letter_combinations(digits)
            assert len(result) == len(set(result))
            assert all(len(combo) == len(digits) for combo in result)


class TestRandomStressAgainstItertoolsProduct:
    def test_many_random_digit_strings_match_an_exhaustive_product(self):
        """The core correctness property: the backtracking search
        must produce exactly the same set of combinations as
        itertools.product over each digit's own letters -
        confirming the shared mutated path list is correctly
        pushed and popped around each recursive call, with no
        combination lost or duplicated."""
        rng = random.Random(1)
        for _ in range(100):
            digits = "".join(rng.choice("23456789") for _ in range(rng.randint(0, 4)))
            assert set(letter_combinations(digits)) == set(_brute_force(digits))
