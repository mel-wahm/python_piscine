#!/usr/bin/python3

class GardenError(Exception):
    """
    An error in case of not enough water on the tank
    """
    pass


class GardenManager:
    """
    Manages a garden with a water tank and plants.
    Handles adding plants, watering, and checking plant health.
    Raises  errors when encountering invalid operations or not enough
    tank water.
    """
    def __init__(self, name, tank):
        """
        Initializing the garden manager with a name and tank
        """
        self.name = name
        self.tank = tank
        self.plants = []

    def check_tank(self):
        """
        Checks if water in tank is sufficient and raise a tank_error
        if not
        """
        if self.tank < 5:
            raise GardenError("Caught GardenError: Not enough water in tank")

    def check_plant_name(self, plant_name):
        """
        Raises an error if plant_name is empty
        """
        if not plant_name:
            raise ValueError("Error adding plant: Plant name cannot be empty!")

    def add_plants(self, plant):
        """
        Adds a plant to the garden manager if it has a
        valid name and prints a message, and raises an error
        if the name is not valid.
        """
        try:
            self.check_plant_name(plant.name)
            print(f"Added {plant.name} successfully")
            self.plants += [plant]
        except ValueError as e:
            print(e)

    def water_plants(self):
        """
        Waters all plants in the garden.
        Prints success messages and prints cleanup
        message after watering.
        """
        for plant in self.plants:
            print(f"Watering {plant.name} - success")
        print("Closing watering system (cleanup)")

    def check_plant_health(self, plants):
        """
        Checks the water and sunlight levels of a given plant.
        raises ValueError if water level is outside 1-10 or
        sunlight hours are outside 2-12.
        prints plant health status if levels are valid.
        """
        if not 1 <= plants.water_tank <= 10:
            if plants.water_tank < 1:
                raise ValueError(f"Error checking {plants.name}: "
                                 f"Water level {plants.water_tank} "
                                 "is too low (min 1)")
            else:
                raise ValueError(f"Error checking {plants.name}: Water level "
                                 f"{plants.water_tank} is too high (max 10)")
        elif not 2 <= plants.temp <= 12:
            if (plants.temp < 2):
                raise ValueError(f"Error checking {plants.name}: "
                                 f"Sunlight hours {plants.temp} "
                                 "is too low (min 2)")
            else:
                raise ValueError(f"Error checking {plants.name}: "
                                 f"Sunlight hours {plants.temp} "
                                 "is too high (max 12)")
        else:
            print(f"{plants.name}: healthy (water: {plants.water_tank}"
                  f", sun: {plants.temp})")


class Plant:
    """
    Represents a plant with a name,
    sunlight hours, and water tank.
    """
    def __init__(self, name, temp, water_tank):
        """
        initializing the plant
        """
        self.name = name
        self.temp = temp
        self.water_tank = water_tank


tomato = Plant("tomato", 8, 5)
lettuce = Plant("lettuce", 5, 15)
empty = Plant("", 15, 12)

garden = GardenManager("garden", 1)

print("=== Garden Management System ===\n")
print("Adding plants to garden...")

garden.add_plants(tomato)
garden.add_plants(lettuce)
garden.add_plants(empty)

print("\nWatering plants...")
print("Opening watering system")

garden.water_plants()

print("\nChecking plant health...")
for plant in garden.plants:
    try:
        garden.check_plant_health(plant)
    except ValueError as e:
        print(e)
print("\nTesting error recovery...")
try:
    garden.check_tank()
except GardenError as e:
    print(e)
finally:
    print("System recovered and continuing...")
print("\nGarden management system test complete!")
