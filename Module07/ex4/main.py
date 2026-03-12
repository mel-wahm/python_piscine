from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform
from ex1 import my_len
print("=== DataDeck Tournament Platform ===\n\n"
      "Registering Tournament Cards...\n")

dragon = TournamentCard("Fire Dragon", 5, 'Rare', 700,
                        1000, 1200, 'dragon_001')
dragon_bases = dragon.__class__.__bases__

print(f"{dragon.name} (ID: {dragon.id}):")
print("- Interfaces: ", end="")
print(f"{[base.__name__ for base in dragon_bases]}")
print(f"- Rating: {dragon.rating}")
print(f"- Record: {dragon.wins}-{dragon.losses}")
print()

wizard = TournamentCard("Ice Wizard", 3, 'Legendary', 50,
                        60, 1150, 'wizard_001')
wizard_bases = wizard.__class__.__bases__


print(f"{wizard.name} (ID: {wizard.id}):")
print("- Interfaces: ", end="")
print(f"{[base.__name__ for base in wizard_bases]}")
print(f"- Rating: {wizard.rating}")
print(f"- Record: {wizard.wins}-{wizard.losses}")
print()

print("Creating tournament match...")
platform = TournamentPlatform()

platform.register_card(dragon)
platform.register_card(wizard)

print("Match result:", end=' ')
print(platform.create_match('dragon_001', 'wizard_001'))
print()

print("Tournament Leaderboard:")
lb = platform.get_leaderboard()
i = 0
while i < my_len(lb):
    print(f'{i + 1}. {lb[i].name} - Rating: {lb[i].rating} '
          f'({lb[i].wins}-{lb[i].losses})')
    i += 1
print()

print("Platform Report:")
print(f'{platform.generate_tournament_report()}')
print()

print("=== Tournament Platform Successfully Deployed! ===\n"
      "All abstract patterns working together harmoniously!")
