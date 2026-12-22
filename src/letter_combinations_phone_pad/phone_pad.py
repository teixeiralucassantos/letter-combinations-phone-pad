"""Letter combinations of a phone keypad digit string, built from
scratch via backtracking: given a string of digits 2-9, each
mapped to a set of letters as on an old telephone keypad, generates
every possible letter combination the digit string could
represent - one letter chosen per digit, in digit order."""

from __future__ import annotations

__all__ = ["letter_combinations", "PhonePadError"]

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


class PhonePadError(ValueError):
    pass


def letter_combinations(digits: str) -> list[str]:
    """Returns every letter combination `digits` could represent,
    in the order backtracking naturally produces them (lexically
    ordered within each digit's own letters, since each digit's
    mapped letters are themselves kept in a fixed, sorted order).

    An empty `digits` string returns an empty list of combinations
    (not a list containing one empty string) - with no digit at
    all, there is no keypad press to resolve into letters, so there
    is nothing to enumerate.

    Backtracking tries each possible letter for the current digit,
    recurses to resolve the remaining digits, then undoes that
    choice and tries the next letter - building up one combination
    at a time via a shared, mutated path list rather than
    constructing len(digits)-many full copies of the growing
    string.
    """
    if not digits:
        return []

    for digit in digits:
        if digit not in _KEYPAD:
            raise PhonePadError(f"digit {digit!r} has no keypad letters (only 2-9 are mapped)")

    results: list[str] = []
    path: list[str] = []

    def backtrack(index: int) -> None:
        if index == len(digits):
            results.append("".join(path))
            return

        for letter in _KEYPAD[digits[index]]:
            path.append(letter)
            backtrack(index + 1)
            path.pop()

    backtrack(0)
    return results
