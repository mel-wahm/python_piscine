#!/usr/bin/python3

def check_temperature(temp_str):
    """
    A function that checks if the temperature is
    reasonable for plants (0 to 40 degrees)
    """
    print(f"\nTesting temperature: {temp_str}")
    try:
        x = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return
    if (0 <= x <= 40):
        print(f"Temperature {x}°C is perfect for plants!")
        return (x)
    elif (x > 40):
        print(f"Error: {x}°C is too hot for plants (max 40°C)")
    else:
        print(f"Error: {x}°C is too cold for plants (min 0°C)")


def test_temperature_input():
    """
    A function that tests multiple cases
    (good input, bad input, extreme values..)
    """
    print("=== Garden Temperature Checker ===")
    check_temperature("25")
    check_temperature("abc")
    check_temperature("100")
    check_temperature("-50")
    print("\nAll tests completed - program didn't crash!")


test_temperature_input()
