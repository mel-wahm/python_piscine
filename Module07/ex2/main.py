from ex2 import EliteCard, Magical
from ex0.Card import Card
from ex2.Combatable import Combatable

print("=== DataDeck Ability System ===")
print()

print("EliteCard capabilities:")
print(f"- {Card.__name__}:"
      f" ['{Card.play.__name__}',"
      f"'{Card.get_card_info.__name__}', '{Card.is_playable.__name__}']")
print(f"- {Combatable.__name__}: "
      f"['{Combatable.attack.__name__}', '{Combatable.defend.__name__}',"
      f"'{Combatable.get_combat_stats.__name__}']")
print(f"- {Magical.__name__}: ['{Magical.cast_spell.__name__}',"
      f"'{Magical.channel_mana.__name__}',"
      f" '{Magical.get_magic_stats.__name__}']")
print()

print("Playing Arcane Warrior (Elite Card):")
print()

arcane_warrior = EliteCard("Arcane Warrior", 15, "Legendary", 5, 10, 8, 3)
print("Combat phase:")
print("Attack result:", arcane_warrior.attack("Enemy"))

print("Defense result:", arcane_warrior.defend(5))

print()
print("Magic phase:")
print("Spell cast:", arcane_warrior.cast_spell("Fireball",
      ["Enemy1", "Enemy2"]))
print("Mana channel:", arcane_warrior.channel_mana(3))

print()
print("Multiple interface implementation successful!")
