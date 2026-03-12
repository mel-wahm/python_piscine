from ex0 import CreatureCard


print("=== DataDeck Card Foundation ===")

print()

print("Testing Abstract Base Class Design:\n")
print("CreatureCard Info:")
fire_dragon = CreatureCard('Fire Dragon', 5, "Legendary", 7, 5)
print(fire_dragon.get_card_info())
print()

print("Playing Fire Dragon with 6 mana available:")
print(f"Playable: {fire_dragon.is_playable(6)}")
print("Play result:", fire_dragon.play({}))

print()
target = "Goblin Warrior"
print(f"{fire_dragon.name} attacks {target}:")
print("Attack result:", fire_dragon.attack_target(target))
print()

print("Testing insufficient mana (3 available):")
print("Playable:", fire_dragon.is_playable(3))
print()

print("Abstract pattern successfully demonstrated!")
