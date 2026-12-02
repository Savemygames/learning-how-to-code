import tkinter as tk


def add(A = int(float(input("Enter the first number: "))) , B = int(float(input("Enter the second number: ")))):
    if not isinstance(A, (int, float)) or not isinstance(B, (int, float)):
        print("Please enter two numbers.")
    try:
        return A + B
    except ValueError as e:
        print(f"Error occurred: {e}")

print(f"The sum of the two numbers is: {add()}")