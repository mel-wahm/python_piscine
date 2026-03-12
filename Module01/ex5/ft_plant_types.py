#!/usr/bin/python3

class Plant:
    """
    A sample class that initializes an instance
    with a name, height, and age.
    """
    def __init__(self, name, height, age):
        """
        Setting the plant's basic attributes
        """
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """
    A child class that takes the attributes of the parent
    class (Plant) and adds a special attribute (flower color)
    """
    def __init__(self, name, height, age, color):
        """
        We initialize out flower with the basic plant's attributes
        plus the flower's color
        """
        super().__init__(name, height, age)
        self.color = color

    def blooming(self):
        """
        A method that prints the flower's blooming state
        """
        print(f"{self.name} is blooming perfectly!")


class Tree(Plant):
    """
    Another child class from the class (Plant) that adds the
    attribute (trunk_size)
    """
    def __init__(self, name, height, age, t_size):
        """
        We initialize out flower with the basic plant's attributes
        plus the tree's trunk_size
        """
        super().__init__(name, height, age)
        self.trunk_size = t_size

    def produce_shade(self):
        """
        A method that prints the how much shade does the tree
        provides.
        """
        print(f"{self.name} provides 100 square meters of shade")


class Vegetable(Plant):
    """
    This child class adds two attributes to the ones it gets
    from the parent class (harvest season, neutral value)
    """
    def __init__(self, name, height, age, h_season, n_value):
        """
        We initialize out flower with the basic plant's attributes
        plus the vegetable's harvest season and its neutral value
        """
        super().__init__(name, height, age)
        self.harvest_season = h_season
        self.neutral_value = n_value


print("=== Garden Plant Types === \n")
oleander = Flower("Oleander", 20, 90, "pink")
lavender = Flower("Lavender", 10, 40, "purple")
flowers = [oleander, lavender]
for flower in flowers:
    print(
        f"{flower.name} ({flower.__class__.__name__}):"
        f" {flower.height}cm, {flower.age} days,"
        f" {flower.color} color"
    )
    flower.blooming()
print("")
maple = Tree("Maple", 1200, 800, 60)
pine = Tree("Pine", 2000, 5000, 40)
trees = [maple, pine]
for tree in trees:
    print(
        f"{tree.name} ({tree.__class__.__name__}):"
        f" {tree.height}cm, {tree.age} days,"
        f" {tree.trunk_size}cm diameter"
    )
    tree.produce_shade()
print("")
spinach = Vegetable("Spinach", 300, 100, "autumn", "vitamin A")
kale = Vegetable("Kale", 40, 60, "winter", "vitamin K")
vegetables = [spinach, kale]
for vegetable in vegetables:
    print(
        f"{vegetable.name} ({vegetable.__class__.__name__})"
        f" {vegetable.height}cm, {vegetable.age} days,"
        f" {vegetable.harvest_season} harvest"
        f"\n{vegetable.name} is rich in {vegetable.neutral_value}"
    )
