#!/usr/bin/python3

print("=== Achievement Tracker System ===")
print()
alice = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
bob = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
charlie = {'level_10', 'treasure_hunter', 'boss_slayer', 'speed_demon',
           'perfectionist'}


print(f"Player Alice achievements: {alice}")

print(f"Player Bob achievements: {bob}")

print(f"Player Charlie achievements: {charlie}")


print()
print("=== Achievement Analytics ===")

all_achievements = alice.union(bob, charlie)
print(f"all_achievements unique achievements: {all_achievements}")

print(f"Total unique achievements: {len(all_achievements)}")
print()

common = alice & bob & charlie
print(f"Common to all_achievements players: {common}")


shared = (alice & bob) | (alice & charlie) | (bob & charlie)
players = [alice, bob, charlie]
count = 0

for player in players:
    if not (player - shared):
        count += 1

print(f"Rare achievements ({count} player): {all_achievements - shared}")
print()
print(f"Alice vs Bob common: {alice.intersection(bob)}")
print(f"Alice unique: {alice.difference(bob)}")
print(f"Bob unique: {bob.difference(alice)}")
