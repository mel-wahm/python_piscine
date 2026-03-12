#!/usr/bin/python3

def check_plant_health(plant_name, water_level, sunlight_hours):
    """
    A function to vaklidate plant name, water level and sunglight
    hours, and raises an error if it encounters a invalid number
    """
    if not plant_name:
        raise ValueError("Error: Plant name cannot be empty!")
    elif not 1 <= water_level <= 10:
        if water_level < 1:
            raise ValueError(f"Error: Water level {water_level} "
                             "is too low (min 1)")
        else:
            raise ValueError(f"Error: Water level {water_level} "
                             "is too high (max 10)")
    elif not 2 <= sunlight_hours <= 12:
        if (sunlight_hours < 2):
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                             "is too low (min 2)")
        else:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                             "is too high (max 12)")
    else:
        print(f"Plant '{plant_name}' is healthy!")


print("=== Garden Plant Health Checker ===")

print("\nTesting good values...")
check_plant_health("tomato", 5, 12)

print("\nTesting empty plant name...")
try:
    check_plant_health("", 10, 5)
except ValueError as e:
    print(e)

print("\nTesting bad water level...")
try:
    check_plant_health("Sunflower", 15, 5)
except ValueError as e:
    print(e)

print("\nTesting bad sunlight hours...")
try:
    check_plant_health("Rose", 5, 0)
except ValueError as e:
    print(e)

print("\nAll error raising tests completed!")
