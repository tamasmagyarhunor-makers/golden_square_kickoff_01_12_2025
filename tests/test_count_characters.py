from lib.count_characters import *
"""
Returns 2 when 2x 'a' characters are found in the string
"""
def test_returns_2_when_2_a_characters_found():
    actual = count_characters("Life is amazing", "a")
    expected = 2

    assert actual == expected

"""
Returns 3 when 3x 'l' characters are found in the string
"""
def test_returns_3_when_3_l_characters_found():
    actual = count_characters("Hello world", "l")
    expected = 3

    assert actual == expected

"""
Returns "Empty string, nothing to count" when the text parameter is just an empty string
"""
def test_retunrs_error_string_when_empty_string_passed_for_text():
    actual = count_characters("", "l")
    expected = "Empty string, nothing to count"

    assert actual == expected