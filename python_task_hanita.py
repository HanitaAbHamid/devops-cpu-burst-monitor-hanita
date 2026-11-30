#!/usr/bin/env python3
# The line above (shebang) tells Linux to execute this script using Python 3

def largest_product(sequence, length):
    # Step 1: Error checking (Bonust Task A)
    # Check if the requested series length is longer than the entire sequence
    if length > len(sequence):
        raise ValueError("The series length must be shorter than the sequence.")
    
    # Check if the requested series length is a negative number
    if length < 0:
        raise ValueError("The series length cannot be negative.")
    
    # Check if every character in the sequence is a valid numeric digit (0-9)12345
    if not sequence.isdigit():
        raise ValueError("The sequence must contain only digits.")

    # Step 2: Initialize variables for finding the largest product
    # Keep track of the highest product found so far
    max_product = 0

    # Step 3: Loop through all valid starting positions in the sequence
    # Example: For a 5-digit sequence and length 3, loop runs for indices 0, 1, and 2
    for i in range(len(sequence) - length + 1):
        # Reset product to 1 at the start of each new series
        product = 1

        # Slice a substring of adjacent digits of the specified length
        # Convert each digit character to an integer and multiply them together
        for digit in sequence[i:i + length]:
            product *= int(digit)

        # Update max_product if the current series product is larger
        if product > max_product:
            max_product = product

    # Step 4: Return the final largest product found
    return max_product


# Step 5: Interactive user input (Bonus Task B)
if __name__ == "__main__":
    # Use a try-except block to catch ValueErrors and display friendly messages
    try:
        # Prompt the user to enter the string of digits
        sequence = input("Enter your numeric sequence: ")
        
        # Prompt the user for the series length and convert it to an integer
        length = int(input("Enter your desired series length: "))
        
        # Call the function and print the largest product
        print("The largest product is:", largest_product(sequence, length))
        
    # Catch any ValueError (from invalid inputs) and display the error message
    except ValueError as error:
        print("Oops, an error occurred:", error)#2&