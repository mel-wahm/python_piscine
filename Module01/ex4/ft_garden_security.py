#!/usr/bin/python3
class SecurePlant:
    """
    SecurePlant class that protects plant data from corruption.

    We make sure that the height and the age that were set for
    a certain instance are non-negative.
    We provide certain methods to safely set and get these attributes.
    """
    def __init__(self, name):
        self.name = name
        self.age = 0
        self.height = 0
        print(f"Plant created: {self.name}")

    def set_height(self, height):
        """
        safely setting the height of each instance after making
        sure the given height is non-negative.
        """
        if height >= 0:
            print(f"height updated: {height}cm [OK]")
            self.height = height
        else:
            print(f"Invalid operation attempted: {height}cm [Rejected]")
            print("Security: Negative height rejected")

    def set_age(self, age):
        """
        safely setting the age of each instance after making
        sure the given age is non-negative.
        """
        if age >= 0:
            print(f"age updated: {age} days [OK]")
            self.age = age
        else:
            print(f"Invalid operation attempted: {age}days [Rejected]")
            print("Security: Negative age rejected")

    def get_height(self):
        """
        returns the instance's current height.
        """
        return self.height

    def get_age(self):
        """
        returns the instance's current age.
        """
        return self.age


print("=== Garden Security System ===")
flower = SecurePlant("Daisy")
flower.set_height(10)
flower.set_age(5)
print("")
flower.set_height(-10)
print("")
print(
    f"Current Plant: {flower.name} "
    f"({flower.get_height()}cm, {flower.get_age()} days)"
)
