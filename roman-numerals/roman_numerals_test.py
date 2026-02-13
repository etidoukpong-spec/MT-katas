import pytest
from roman_numerals import *

def test_converts_zero():
    assert convert_to_numerals(0) == "Invalid operation"

# Validate the pattern of numbers added together including other numbers that follow the same pattern e.g. 52
# Includes horizontal (e.g. 1-3) and vertical (e.g. 11, 21, 31)
@pytest.mark.parametrize("decimal_number,expected_roman_numeral", [(3,"III"), (2,"II"), (1,"I")])
def test_horizontal_digit_pattern(decimal_number, expected_roman_numeral):
        assert convert_to_numerals(decimal_number) == expected_roman_numeral

@pytest.mark.parametrize("decimal_number,expected_roman_numeral", [(30,"XXX"), (20,"XX"), (10,"X")])
def test_vertical_digit_pattern(decimal_number, expected_roman_numeral):
        assert convert_to_numerals(decimal_number) == expected_roman_numeral

# Validate the one before pattern for 4 and 9 including other numbers that follow the same pattern e.g. 44; 19
# 4, 9, 40 and 90, 400, 900, are subtractive pairs

# Validate that the correct symbol is mapped to a number
# 1 = I, 5 = V, 

# Testing to see if roman numeral conversion is performed in the correct way
    # def test_converts_one():
    #     .assert convert_to_numerals(1), 'I')

# Edge cases so what happens if the user were to input 0?