#!/usr/bin/python3

def water_plants(plant_list):
    """
    A function that demonstrates a watering system, gors
    through each plant in the list, and make sure its valid,
    with the message inside the finally bloc always executed
    """
    print("Opening watering system")

    try:
        for plant in plant_list:
            try:
                print("Watering " + plant)
            except Exception:
                print(f"Error: Cannot water {plant} - invalid plant!")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system():
    """
    A function to test multiple cases
    (Good blants, bad plants) and showing that the cleanup message
    always happens
    """
    print("=== Garden Watering System ===")
    print()
    print("Testing normal watering...")
    plants = ["tomato", "lettuce", "carrots"]
    water_plants(plants)
    print("Watering completed successfully!")
    print()
    print("Testing with error...")
    plants = ["tomato", None]
    water_plants(plants)
    print()
    print("Cleanup always happens, even with errors!")


test_watering_system()
