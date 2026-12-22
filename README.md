# letter-combinations-phone-pad

Letter combinations of a phone keypad digit string, built entirely
from scratch via backtracking: given digits 2-9, generates every
possible letter combination the digits could represent, one letter
chosen per digit, in digit order.

## Decisions worth knowing

- **An empty digit string returns an empty list, not a list
  containing one empty string** - with no digit at all, there is
  no keypad press to resolve into letters, so there is genuinely
  nothing to enumerate, distinct from "one combination that
  happens to be empty."
- **Combinations are built via a single shared, mutated path list**
  (append a letter, recurse, pop it back off), rather than
  constructing a new growing string at every recursive level - this
  avoids `len(digits)`-many string copies for a problem whose
  combinatorial output already grows exponentially in the digit
  count.
- **Every digit must map to known keypad letters (2-9 only)** -
  `0` and `1` have no letters on a classic phone keypad, so a
  digit string containing either is rejected outright rather than
  silently producing incomplete or wrong combinations.

## Usage

```python
from letter_combinations_phone_pad import letter_combinations

letter_combinations("23")
# ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a T9-predictive-text
scenario (48 combinations for `"727"`), the classic two-digit
example, validation, uniqueness checks, and 100 random digit
strings matched against an exhaustive `itertools.product`
reference.

- `test_many_random_digit_strings_match_an_exhaustive_product` is
  the strongest available correctness check - confirming the
  shared mutated path list is correctly pushed and popped around
  each recursive call, with no combination lost or duplicated.
- `test_every_combination_is_unique_and_the_right_length` is a
  structural sanity check independent of any specific expected
  output.

## Known limitations

- Only digits 2-9 are supported, matching the classic phone-keypad
  layout; there is no support for a custom digit-to-letters mapping.
- The combinatorial output size is exponential in the number of
  digits (up to 4^n for an all-"7"/"9" input), so this is not
  intended for very long digit strings.
