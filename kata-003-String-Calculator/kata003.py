import re

def calculate_sum(numbers):
    total_sum = 0
    negative_numbers = []
    decimal_numbers = False
    position = 0
    errors = []

    for num_str in numbers:
        if num_str == "":
            # Empty string means two consecutive delimiters or trailing delimiter
            errors.append(f"Number expected but EOF found at position {position}")
        try:
            num = float(num_str)
            if num < 0:
                # Collect negative numbers instead of raising immediately
                negative_numbers.append(num_str)
            total_sum += num
            if not num.is_integer():
                # Track if any decimal number was found to format the output correctly
                decimal_numbers = True
        except ValueError:
            # Float conversion failed — invalid character found at this position
            errors.append(f"Number expected but '{num_str}' found at position {position}")
        position += len(num_str) + 1

    if negative_numbers:
        # Report all negative numbers found in a single error message
        errors.append(f"Negative not allowed: {', '.join(negative_numbers)}")

    if errors:
        # Raise a single ValueError with all collected error messages joined by newline
        raise ValueError("\n".join(errors))

    if decimal_numbers:
        # Keep decimal format if any input was a decimal number
        return str(round(total_sum, 10))
    if total_sum == int(total_sum):
        # Return as integer string if result is a whole number
        return str(int(total_sum))
    return str(total_sum)


def stringAdder(numbers):
    errors = []

    # Empty string returns "0"
    if not numbers:
        return "0"

    # Default delimiters are comma and newline
    delimiters = ",\n"

    # Check for custom delimiter declaration at the start of the string (e.g. "//;\n")
    custom_delimiter = None
    custom_delimiter_pattern = r"^//(.+)\n"
    custom_delimiter_match = re.match(custom_delimiter_pattern, numbers)

    # Check for invalid newline after comma before processing custom delimiter
    invalid_inline_match = re.search(r",\s*\n", numbers)

    if custom_delimiter_match:
        # Extract the custom delimiter and remove the declaration from the input
        custom_delimiter = custom_delimiter_match.group(1)
        delimiters = re.escape(custom_delimiter)
        numbers = numbers[custom_delimiter_match.end():]
    elif invalid_inline_match:
        # Newline found right after a comma — report position of the newline
        errors.append(f"Number expected but '\\n' found at position {invalid_inline_match.start() + 1}.")

    if custom_delimiter:
        # Dot and dash are reserved for decimals and negative numbers
        if custom_delimiter in ['.', '-']:
            errors.append(f"'{custom_delimiter}' is not allowed as a delimiter.")

        # Check for any character that is not a digit, dot, dash, or the custom delimiter
        invalid_match = re.search(f"[^0-9.\\-{re.escape(custom_delimiter)}]", numbers)
        if invalid_match:
            errors.append(f"'{custom_delimiter}' expected but '{invalid_match.group()}' found at position {invalid_match.start()}.")

    # Multi-character delimiters cannot use character class brackets — split directly
    if custom_delimiter and len(custom_delimiter) > 1:
        number_list = re.split(re.escape(custom_delimiter), numbers)
    else:
        number_list = re.split(f"[{delimiters}]", numbers)

    if errors:
        raise ValueError("\n".join(errors))

    return calculate_sum(number_list)


if __name__ == "__main__":
    numbers = input("Enter a string of numbers separated by commas, newlines, or a custom delimiter: ")
    result = stringAdder(numbers)
    print(f"The sum of the numbers is: {result}")