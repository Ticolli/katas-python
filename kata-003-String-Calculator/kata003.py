import re



def calculate_sum(numbers):
    # Initialize variables to track the sum and any negative numbers found
    total_sum = 0
    negative_numbers = []
    decimal_numbers = False
    position = 0 # Position tracker for error reporting
    errors = [] # List to collect error messages

    for num_str in numbers:
        if num_str == "":
            # If an empty string is encountered, it means a delimiter was found without a number
            errors.append(f"Number expected but EOF found at position {position}")
        try:
            num = float(num_str) # Convert the string to a float
            if num < 0:
                negative_numbers.append(num_str) # Collect negative numbers for error reporting
            total_sum += num # Add the number to the total sum
            if not num.is_integer():
                decimal_numbers = True # Mark that a decimal number was found
        except ValueError:
            # If conversion fails, it means an invalid delimiter was found
            errors.append(f"Number expected but '{num_str}' found at position {position}")
        position += len(num_str) + 1 # Update position (length of number + delimiter)

    if negative_numbers:
        errors.append(f"Negative not allowed: {', '.join(negative_numbers)}") # Report all negative numbers found

    if errors:
        raise ValueError("\n".join(errors))
    if decimal_numbers:
        return str(round(total_sum, 10))
    if total_sum == int(total_sum):
        return str(int(total_sum))
    return str(total_sum)

# Implement the stringAdder function 
def stringAdder(numbers):
    errors = [] # List to collect error messages

    #Step 1: Handle empty string case
    # If the input string is empty, return "0"
    if not numbers:
        return "0"
    
    #step 2: return the sum of the numbers in the string
    # Define the default delimiters (comma and newline)
    delimiters = ",\n"

    # Check for custom delimiter syntax at the beginning of the string
    custom_delimiter = None 
    custom_delimiter_pattern = r"^//(.+)\n" 
    custom_delimiter_match = re.match(custom_delimiter_pattern, numbers) 

    invalid_inline_match = re.search(r",\s*\n", numbers) 
    if custom_delimiter_match:
        custom_delimiter = custom_delimiter_match.group(1)
        delimiters = re.escape(custom_delimiter) 
        numbers = numbers[custom_delimiter_match.end():]
    elif invalid_inline_match:
            errors.append(f"Number expected but '\\n' found at position {invalid_inline_match.start() + 1}.") 
    if custom_delimiter:
        if custom_delimiter in ['.', '-']: 
            errors.append(f"'{custom_delimiter}' is not allowed as a delimiter.") 
        invalid_match = re.search(f"[^0-9.\\-{re.escape(custom_delimiter)}]", numbers) 
        if invalid_match: 
            errors.append(f"'{custom_delimiter}' expected but '{invalid_match.group()}' found at position {invalid_match.start()}.")  
        
    if custom_delimiter and len(custom_delimiter) > 1:
        number_list = re.split(re.escape(custom_delimiter), numbers)
    else:
        number_list = re.split(f"[{delimiters}]", numbers)
    
    if errors:
        raise ValueError("\n".join(errors))
    return calculate_sum(number_list)

# Test cases to validate the implementation of stringAdder
if __name__ == "__main__":
    numbers = input("Enter a string of numbers separated by commas or newlines (or with a custom delimiter): ") # Prompt the user to enter a string of numbers with delimiters

    result = stringAdder(numbers) # Call the stringAdder function with the user input and store the result

    print(f"The sum of the numbers is: {result}") # Print the result to the user
    