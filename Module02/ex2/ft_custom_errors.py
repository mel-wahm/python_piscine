#!/usr/bin/python3

class GardenError(Exception):
    """
    A basic error for garden problems
    """
    pass


class PlantError(GardenError):
    """
    For problems with plants (inherits from GardenError)
    """
    pass


class WaterError(GardenError):
    """
    For problems with watering (inherits from GardenError)"
    """
    pass


class Plant:
    """
    class of a plant with the attributes: name, temp and water tank.
    """
    def __init__(self, name, temp, water_tank):
        self.name = name
        self.temp = temp
        self.water_tank = water_tank


def temp_check(plant):
    """
    A function to check the temperatures
    """
    if (plant.temp < 0 or plant.temp > 40):
        raise PlantError(f"The {plant.name} plant is wilting!")


def water_check(plant):
    """
    A function to check the water in the tank
    """
    if (plant.water_tank < 30):
        raise WaterError("Not enough water in the tank!")


print("=== Custom Garden Errors Demo ===")
print("")
tomato = Plant("tomato", 41, 29)

print("Testing PlantError...")
try:
    temp_check(tomato)
except PlantError as e:
    print(f"Caught {e.__class__.__name__}: {e}")
print("")

print("Testing WaterError...")
try:
    water_check(tomato)
except WaterError as e:
    print(f"Caught {e.__class__.__name__}: {e}")
print("")

print("Testing catching all garden errors...")

for check in (temp_check, water_check):
    try:
        check(tomato)
    except GardenError as e:
        print(f"Caught a garden error: {e}")
print("")
print("All custom error types work correctly!")
