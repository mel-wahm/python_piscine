#!/usr/bin/python3
class Plant:
    """
    Base class for a plant with name, age, height, temperature, and owners.
    """

    def __init__(self, name, age, height, temperature):
        """
        initalize the instance with the given attributes
        """
        self.name = name
        self.age = age
        self.height = height
        self.temperature = temperature
        self.plant_owners = []

    def grow(self):
        """
        incerements the plant's age and height by one
        and print a growing message
        """
        print(f"{self.name} grew 1cm.")
        self.height += 1
        self.age += 1

    def get_info(self):
        """
        returns the plant's information
        """
        return (
            f"-- {self.name}: {self.age} days, {self.height}cm,"
            f" {self.temperature}°c"
        )


class FloweringPlant(Plant):
    """
    Base class for a plant with name, age,
    height, temperature, color, and owners.
    """
    def __init__(self, name, age,  height, temperature, color):
        """
        initalize the instance with the given attributes
        """
        super().__init__(name, age, height, temperature)
        self.color = color

    def get_info(self):
        """
        returns the plant's information
        """
        return (super().get_info() + f", {self.color} flowers (blooming)")


class PrizeFlower(FloweringPlant):
    """
    Base class for a plant with name, age, height, temperature, color
    points, and owners.
    """
    def __init__(self, name, age, height, temperature, color,  points):
        """
        initalize the instance with the given attributes
        """
        super().__init__(name, age, height, temperature, color)
        self.points = points

    def get_info(self):
        """
        returns the plant's information
        """
        return (super().get_info() + f", prize points: {self.points}")


class GardenManager:
    """
    Manages a collection of plants and analytics.
    """
    all_managers = []

    def __init__(self, manager_name):
        """
        Initializes the manager with a name, and a list for the
        plants he owns
        """
        self.name = manager_name
        self.plants = []
        GardenManager.all_managers.append(self)

    def add_plant(self, plant):
        """
        Adds a plant to the manager's list of plants
        """
        print(f"{plant.name} has been added to {self.name}'s garden!")
        if self not in plant.plant_owners:
            plant.plant_owners.append(self)
        self.plants.append(plant)

    class GardenStats:
        """
        Calculates statistics regarding our manager
        """
        def __init__(self, manager):
            """"
            Initialize stats with reference to a manager.
            """
            self.manager = manager

        def counter(self):
            """
            return number of
            """
            counter = 0
            for p in self.manager.plants:
                counter += 1
            return counter

        def count_type(self):
            """
            Print counts of regular, flowering, and prize flowers.
            """
            plant_count = 0
            flower_count = 0
            prize_count = 0
            for p in self.manager.plants:
                if p.__class__.__name__ == "PrizeFlower":
                    prize_count += 1
                elif p.__class__.__name__ == "FloweringPlant":
                    flower_count += 1
                elif p.__class__.__name__ == "Plant":
                    plant_count += 1
            print(
                f"({plant_count} regular, "
                f"{flower_count} flowering, "
                f"and {prize_count} prize flowers)"
            )

    growth_counter = 0

    def growing(self):
        """
        Grow all plants in the garden and increment
        global growth counter.
        """
        print(f"{self.name} is helping all plants grow...")
        for plants in self.plants:
            plants.grow()
            GardenManager.growth_counter += 1

    @staticmethod
    def temp_check(temp):
        """
        a static method that validates the temperature of a plant
        """
        return 10 < temp < 30

    @staticmethod
    def length_check(length):
        """
        a static method that validates the length of a plant
        """
        return length < 100

    def create_garden_network(self):
        """
        we create a list of the other managers that our manager shares
        plants with
        """
        tmplist = []
        for plant in self.plants:
            for owners in plant.plant_owners:
                if owners is not self:
                    if owners not in tmplist:
                        tmplist.append(owners)
        return (tmplist)

    def score(self):
        """
        We calculate the score for each garden
        (Plant's height + its prize points
        (if its a prizeflower))
        """
        score = 0
        for plant in self.plants:
            if plant.__class__.__name__ == "Plant" \
             or plant.__class__.__name__ == "FloweringPlant":
                score += plant.height
            elif (plant.__class__.__name__ == "PrizeFlower"):
                score += plant.height + plant.points
        return score

    def garden_summary(self):
        """
        Displaying all the info regarding our manager's garden
        """
        print(f"\n=== {self.name}'s Garden Report ===")
        print("Plants in garden:")
        for p in self.plants:
            print(p.get_info())
        GardenManager.GardenStats(self).count_type()
        print("")
        local_growth = 0
        for p in self.plants:
            p.grow()
            local_growth += 1
            GardenManager.growth_counter += 1
        print("")
        print(
            f"Plants added: {GardenManager.GardenStats(self).counter()}"
            f", Total growth {local_growth}"
        )
        print("")
        safe = 1
        for p in self.plants:
            if not (GardenManager.temp_check(p.temperature)):
                print("Temperature status: Danger! "
                      f"Check {p.name}'s temps")
                safe = 0
        if (safe == 1):
            print("Temperature status: all plants are safe")
        safe = 1
        for p in self.plants:
            if GardenManager.length_check(p.height) == 0:
                print(f"Length status: {p.name} needs cutting!!")
                safe = 0
        if (safe == 1):
            print("Length status: all plants are at a valid height")
        print("")
        if (len(self.create_garden_network()) == 0):
            print(f"{self.name} has no networking")
        else:
            print(f"{self.name} shares other plants with: ")
            for manager in self.create_garden_network():
                print(manager.name)
        print("==============================\n")

    @classmethod
    def management_summary(cls):
        """
        A class method that displays the infos of our
        management
        """
        print("=== Garden management summary ===")
        print(f"We managed gardens for {len(cls.all_managers)} managers: ")
        for p in cls.all_managers:
            print(p.name)
        print("")
        count = 0
        for manager in cls.all_managers:
            count += len(manager.plants)
        print(f"We took care of {count} plants")
        print(f"We helped plants grow +{cls.growth_counter}cms")
        print("")
        print("Garden scores: ")
        for manager in cls.all_managers:
            print(f"{manager.name}: {manager.score()}")
        print("=================================")


print("=== Garden management system demo ===\n")
lavender = Plant("Lavender", 10, 90, 25)
basil = Plant("Basil", 5, 30, 20)
rose = FloweringPlant("Rose", 7, 50, 22, "Red")
tulip = FloweringPlant("Tulip", 4, 40, 18, "Yellow")
orchid = PrizeFlower("Orchid", 3, 60, 24, "White", 100)
sunflower = PrizeFlower("Sunflower", 2, 150, 38, "Orange", 200)
daisy = PrizeFlower("Daisy", 1, 35, 21, "Pink", 50)


carrie = GardenManager("Carrie")
martin = GardenManager("Martin")
lucas = GardenManager("Lucas")

carrie.add_plant(lavender)
carrie.add_plant(tulip)
carrie.add_plant(rose)
carrie.add_plant(daisy)

martin.add_plant(tulip)
martin.add_plant(daisy)
martin.add_plant(orchid)
martin.add_plant(sunflower)

lucas.add_plant(daisy)
lucas.add_plant(rose)
lucas.add_plant(basil)

carrie.garden_summary()
martin.garden_summary()
lucas.garden_summary()


GardenManager.management_summary()
