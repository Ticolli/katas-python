import pytest
import re
from kata003 import stringAdder


def test_empty_string():
    # Empty string should return "0"
    assert stringAdder("") == "0"

def test_single_number():
    # Single number should return the number as a string
    assert stringAdder("1") == "1"

def test_multiple_numbers():
    # Multiple numbers separated by comma should return their sum
    assert stringAdder("1,2") == "3"

def test_decimal_numbers():
    # Decimal numbers should return the sum with decimal format
    assert stringAdder("1.5,2.5") == "4.0"

def test_newline_delimiter():
    # Newline should be accepted as a valid delimiter alongside comma
    assert stringAdder("1\n2,3") == "6"

def test_newline_delimiter_error():
    # Newline immediately after a comma is invalid
    # Expected error: "Number expected but '\n' found at position X."
    with pytest.raises(ValueError) as exc_info:
        stringAdder("175.2,\n35")
    match = re.search(r"Number expected but '\\n' found at position (\d+)", str(exc_info.value))
    # (\d+) captures the position number — str(exc_info.value) converts the exception to string
    assert match is not None
    assert match.group(1) == "6"

def test_custom_delimiter():
    # Custom single-character delimiters declared with //[sep]\n syntax
    assert stringAdder("//;\n1;2") == "3"
    assert stringAdder("//|\n1|2|3") == "6"
    # Custom multi-character delimiter
    assert stringAdder("//sep\n2sep3") == "5"
    assert stringAdder("//sep\n2.3sep3.7sep4") == "10.0"

def test_invalid_custom_delimiter():
    # Using a different delimiter than the declared one should raise an error
    # Expected error: "'[expected]' expected but '[found]' found at position X."
    with pytest.raises(ValueError) as exc_info:
        stringAdder("//|\n1|2,3")
    error_msg = str(exc_info.value)
    match = re.search(r"'(.+)' expected but '(.+)' found at position (\d+)", error_msg)
    assert match is not None
    assert match.group(1) == "|"   # expected delimiter
    assert match.group(2) == ","   # found delimiter
    assert match.group(3) == "3"   # position of the error

def test_dot_as_custom_delimiter():
    # Dot is reserved for decimal numbers and cannot be used as a delimiter
    with pytest.raises(ValueError) as exc_info:
        stringAdder("//.\n1.2.3")
    error_msg = str(exc_info.value)
    match = re.search(r"'(.+)' is not allowed as a delimiter.", error_msg)
    assert match is not None
    assert match.group(1) == "."

def test_dash_as_custom_delimiter():
    # Dash is reserved for negative numbers and cannot be used as a delimiter
    with pytest.raises(ValueError) as exc_info:
        stringAdder("//-\n1-2-3")
    error_msg = str(exc_info.value)
    match = re.search(r"'(.+)' is not allowed as a delimiter.", error_msg)
    assert match is not None
    assert match.group(1) == "-"

def test_EOF_error():
    # Trailing delimiter at end of string is invalid
    # Expected error: "Number expected but EOF found"
    with pytest.raises(ValueError) as exc_info:
        stringAdder("1,2,")
    assert "Number expected but EOF found" in str(exc_info.value)

def test_negative_number():
    # Single negative number should raise an error listing the negative value
    # Expected error: "Negative not allowed: -X"
    with pytest.raises(ValueError) as exc_info:
        stringAdder("1,-2,3")
    error_msg = str(exc_info.value)
    match = re.search(r"Negative not allowed: (.+)", error_msg)
    assert match is not None
    assert match.group(1) == "-2"

def test_multiple_negative_numbers():
    # Multiple negative numbers should all be listed in a single error message
    with pytest.raises(ValueError) as exc_info:
        stringAdder("1,-2,3,-4")
    error_msg = str(exc_info.value)
    match = re.search(r"Negative not allowed: (.+)", error_msg)
    assert match is not None
    assert match.group(1) == "-2, -4"

def test_multiple_errors():
    # Multiple errors should all be reported in a single exception separated by newlines
    # "-1,,2" triggers both a negative number error and an EOF error
    with pytest.raises(ValueError) as exc_info:
        stringAdder("-1,,2")
    error_msg = str(exc_info.value)
    assert "Number expected but EOF found" in error_msg
    match = re.search(r"Negative not allowed: (.+)", error_msg)
    assert match is not None
    assert match.group(1) == "-1"