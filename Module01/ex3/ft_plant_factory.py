#!/usr/bin/python3
class Plant:
    """
    Creates Plant instances and displays their initial
    information (name, age, and height).
    """
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.Age = age

    def get_info(self):
        print(f"Created: {self.name} ({self.height}cm, {self.Age} days)")


print("=== Plant Factory Output ===\n")
Plants = [
    Plant("Cactus", 25, 100),
    Plant("Daisy", 10, 25),
    Plant("Bamboo", 120, 200),
    Plant("Pine", 120, 600),
    Plant("Lily", 30, 40),
    Plant("Sakura", 20, 50),
    Plant("Ghost", 5, 100)
]
for p in Plants:
    p.get_info()
print("\nTotal plants created:", len(Plants))
print("=============================")
