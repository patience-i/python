#!/usr/bin/env python3
"""
Simple Calculator - Basic Version
Demonstrates basic arithmetic operations, variables, and data types.
"""

# Program title and description
program_title = "Simple Calculator"
version = "1.0"

print(f"Welcome to {program_title} v{version}")
print("This program performs basic arithmetic operations.")
print("-" * 40)

# Get user input for two numbers
print("Please enter two numbers and an operation.")

# Input first number and store in variable
first_number = float(input("Enter first number: "))

# Input second number and store in variable  
second_number = float(input("Enter second number: "))

# Input operation and store in variable
operation = input("Enter operation (+, -, *, /): ")

# Variable to store the result
result = 0

# Perform calculation based on operation
if operation == "+":
    result = first_number + second_number
    operation_name = "addition"
elif operation == "-":
    result = first_number - second_number
    operation_name = "subtraction"
elif operation == "*":
    result = first_number * second_number
    operation_name = "multiplication"
elif operation == "/":
    if second_number != 0:
        result = first_number / second_number
        operation_name = "division"
    else:
        print("Error: Cannot divide by zero!")
        exit()
else:
    print(f"Error: '{operation}' is not a valid operation!")
    exit()

# Display the result in the requested format
print(f"\nResult: {first_number} {operation} {second_number} = {result}")

# Additional information about variables and data types
print(f"\nOperation performed: {operation_name}")
print(f"Data types used:")
print(f"  First number: {type(first_number).__name__}")
print(f"  Second number: {type(second_number).__name__}")
print(f"  Operation: {type(operation).__name__}")
print(f"  Result: {type(result).__name__}")

# String operations example
result_as_string = str(result)
message = f"The answer is {result_as_string}"
print(f"\nString example: {message}")
print(f"Length of result string: {len(result_as_string)}")
