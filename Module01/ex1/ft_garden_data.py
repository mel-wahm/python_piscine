#!/usr/bin/python3
class Plant:
    """
    A sample class that initializes an instance
    with a name, height, and age.
    """
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


Sakura = Plant("Sakura", 25, 30)
Sunflower = Plant("Sunflower", 80, 45)
Tulip = Plant("Tulip", 15, 120)
plants = [Sakura, Sunflower, Tulip]
print("=== Garden Plant Registry ===")
for plant in plants:
    print(f"{plant.name}: {plant.height}cm, {plant.age} days old")
