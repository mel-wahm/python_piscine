def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda art: art['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda p: p['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda string: '* ' + string + ' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        return {}
    mp = max(mages, key=lambda p: p['power'])
    lp = min(mages, key=lambda p: p['power'])
    sm = sum(map(lambda m: m['power'], mages))
    avg = round(sm / len(mages), 2)
    return {
        'max_power': mp['power'],
        'min_power': lp['power'],
        'avg_power': avg
    }


artifacts = [
    {'name': 'Amulet of Strength', 'power': 50},
    {'name': 'Ring of Wisdom', 'power': 30},
    {'name': 'Cloak of Invisibility', 'power': 70},
    {'name': 'Boots of Speed', 'power': 40},
    {'name': 'Staff of Fire', 'power': 60}
]

mages = [
    {'name': 'Gandalf', 'power': 100},
    {'name': 'Merlin', 'power': 90},
    {'name': 'Morgana', 'power': 80},
    {'name': 'Saruman', 'power': 70},
    {'name': 'Radagast', 'power': 60},
    {'name': 'Elminster', 'power': 50}
]

spells = ['Fireball', 'Ice Shard', 'Lightning Bolt']


# testing artifact_sorter
sorted_artifacts = artifact_sorter(artifacts)
print("Sorted Artifacts:")
for artifact in sorted_artifacts:
    print(artifact)


# testing power_filter
filtered_mages = power_filter(mages, 75)
print("\nMages with power >= 75:")
for mage in filtered_mages:
    print(mage)


# testing spell_transformer
transformed_spells = spell_transformer(spells)
print("\nTransformed Spells:")
for spell in transformed_spells:
    print(spell)


# testing mage_stats
stats = mage_stats(mages)
print("\nMage Stats:")
print(stats)
