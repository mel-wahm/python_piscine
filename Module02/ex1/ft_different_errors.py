#!/usr/bin/python3

def garden_operations():
    """
    A function that tests and catches multiple errors
    """
    print("\nTesting ValueError...")
    try:
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    print("\nTesting ZeroDivisionError...")
    try:
        5 / 0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    print("\nTesting FileNotFoundError...")
    try:
        open("missing.txt")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")
    dictionary = {"name": "med", "age": 23}
    print("\nTesting KeyError...")
    try:
        print(dictionary["height"])
    except KeyError:
        print("Caught KeyError: 'height'")
    print("\nTesting multiple errors together...")
    try:
        5 / 0
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")


def test_error_types():
    """
    A function that tests that the program did not crash
    during the first function.
    """
    print("=== Garden Error Types Demo ===")
    garden_operations()
    print("\nAll error types tested successfully!")


test_error_types()
