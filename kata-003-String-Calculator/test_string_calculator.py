import pytest
import re
from kata003 import stringAdder

def test_empty_string():
    assert stringAdder("") == "0"

def test_single_number():
    assert stringAdder("1") == "1"

def test_multiple_numbers():
    assert stringAdder("1,2") == "3"

def test_decimal_numbers():
    assert stringAdder("1.5,2.5") == "4.0"

def test_newline_delimiter():
    assert stringAdder("1\n2,3") == "6"

def test_newline_delimiter_error():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("175.2,\n35")
    match = re.search(r"Number expected but '\\n' found at position (\d+)", str(exc_info.value)) #(\d+) -> regex to capture the position number str(exc_info.value)) -> convert the exception message to string
    assert match is not None # Check if the regex matched
    assert match.group(1) == "6" # Check if the captured position is correct

def test_custom_delimiter():
    assert stringAdder("//;\n1;2") == "3"
    assert stringAdder("//|\n1|2|3") == "6"
    assert stringAdder("//sep\n2sep3") == "5"
    assert stringAdder("//sep\n2.3sep3.7sep4") == "10.0"

def test_invalid_custom_delimiter():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("//|\n1|2,3")
    error_msg = str(exc_info.value) # Convert the exception message to string
    match = re.search(r"'(.+)' expected but '(.+)' found at position (\d+)", error_msg) # Regex to capture the expected delimiter, found delimiter, and position
    assert match is not None # Check if the regex matched
    assert match.group(1) == "|"   # expected delimiter
    assert match.group(2) == ","   # found delimiter
    assert match.group(3) == "3"   # position of the error

def test_dot_as_custom_delimiter():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("//.\n1.2.3")
    error_msg = str(exc_info.value) # Convert the exception message to string
    match = re.search(r"'(.+)' is not allowed as a delimiter.", error_msg) # Regex to capture the expected delimiter, found delimiter, and position
    assert match is not None # Check if the regex matched
    assert match.group(1) == "."   # expected delimiter

def test_dash_as_custom_delimiter():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("//-\n1-2-3")
    error_msg = str(exc_info.value) # Convert the exception message to string
    match = re.search(r"'(.+)' is not allowed as a delimiter.", error_msg) # Regex to capture the expected delimiter, found delimiter, and position
    assert match is not None # Check if the regex matched
    assert match.group(1) == "-" 

def test_EOF_error():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("1,2,")
    assert "Number expected but EOF found" in str(exc_info.value) # Check if the error message contains the expected text

def test_negative_number():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("1,-2,3")
    error_msg = str(exc_info.value) # Convert the exception message to string
    match = re.search(r"Negative not allowed: (.+)", error_msg) # Regex to capture the negative numbers in the error message
    assert match is not None # Check if the regex matched
    assert match.group(1) == "-2" # Check if the captured negative number is correct

def test_multiple_negative_numbers():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("1,-2,3,-4")
    error_msg = str(exc_info.value) # Convert the exception message to string
    match = re.search(r"Negative not allowed: (.+)", error_msg) # Regex to capture the negative numbers in the error message
    assert match is not None # Check if the regex matched
    assert match.group(1) == "-2, -4" # Check if the captured negative numbers are correct

def test_multiple_errors():
    with pytest.raises(ValueError) as exc_info: # Use pytest.raises to check for ValueError and capture the exception info
        stringAdder("-1,,2")
    error_msg = str(exc_info.value) # Convert the exception message to string
    assert "Number expected but EOF found" in error_msg # Check if the error message contains the expected text for EOF error
    match = re.search(r"Negative not allowed: (.+)", error_msg) # Regex to capture the negative numbers in the error message
    assert match is not None # Check if the regex matched
    assert match.group(1) == "-1" # Check if the captured negative number is correct
