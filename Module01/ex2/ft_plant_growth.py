#!/usr/bin/python3
class Plant:
    """
    A Plant class that simulates a week of growth
    for multiple plants
    """
    def __init__(self, name, height, age):
        """
        Initialize an instance with a name, height
        and an age.
        """
        self.name = name
        self.height = height
        self.Age = age

    def age(self, days):
        """
        Updates the instance's age with a certain number
        of days.
        """
        self.Age += days

    def grow(self, length):
        """
        Increases the height of the plant after 1 day.
        """
        self.height += length

    def get_info(self):
        """
        Prints the informations of the plant
        """
        print(f"{self.name}: {self.height}cm, {self.Age} days old")


Daisy = Plant("Daisy", 10, 20)
Sunflower = Plant("Sunflower", 15, 42)
Sakura = Plant("Sakura", 12, 24)
plants = [Daisy, Sunflower, Sakura]
x = [Daisy.height, Sunflower.height, Sakura.height]
print("=== Day 1 ===")
for plant in plants:
    plant.get_info()
for plant in plants:
    plant.age(7)
for i in range(1, 7):
    Daisy.grow(1)
    Sunflower.grow(2)
    Sakura.grow(1)
y = [Daisy.height, Sunflower.height, Sakura.height]
growth = [y[i] - x[i] for i in range(len(plants))]
print("\n=== Day 7 ===")
for plant in plants:
    plant.get_info()
print("")
for i in range(len(plants)):
    print(f"{plants[i].name} grew +{growth[i]}cm this week")
