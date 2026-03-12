#!/usr/bin/python3

def get_stat(players):
    """
    Prints detailed inventory
    statistics for a player's items
    """
    weapon = 0
    consumable = 0
    armor = 0
    total_worth = 0
    total_count = 0
    for key, value2 in players.items():
        print(f"{key} ({value2['cat']}, {value2['rarity']}): "
              f"{value2['amount']}x @ {value2['price']} "
              f"gold each = { value2['amount'] *  value2['price']} gold")

        total_worth += value2.get('amount') * value2.get('price')
        total_count += value2.get('amount')

        if (value2['cat'] == 'weapon'):
            weapon += value2.get('amount')

        if (value2['cat'] == 'consumable'):
            consumable += value2.get('amount')

        if (value2['cat'] == 'armor'):
            armor += value2.get('amount')
    print()
    print(f"Inventory value: {total_worth} gold")
    print(f"Item count: {total_count} items")
    print(f"Categories: weapon({weapon}), "
          f"consumable({consumable}), armor({armor})")
    print()


def calculate_worth(player):
    """
    Calculates and returns the total gold
    value of all items in a player's inventory.
    """
    worth = 0
    for key, value2 in player.items():
        worth += value2.get('amount') * value2.get('price')
    return worth


def calculate_items(player):
    """
    "Calculates and returns the total number of
    items a player has."
    """
    items = 0
    for key, value2 in player.items():
        items += value2.get('amount')
    return items


def get_rare(players):
    """
    "Returns a list of all item names
    across players that have a rarity of 'rare'."
    """
    rare = []
    for key, value in players.items():
        for key2, value2 in value.items():
            if (value2['rarity'] == 'rare'):
                rare += [key2]
    return rare


players = {
    'alice': {
        "sword": {
                "cat": "weapon",
                "amount": 1,
                "rarity": "rare",
                "price": 500
                },


        "potion": {
                "cat": "consumable",
                "amount": 5,
                "rarity": "common",
                "price": 50},


        "shield": {
                "cat": "armor",
                "amount": 1,
                "rarity": "uncommon",
                "price": 200
                }
    },
    'bob': {
        "magic_ring": {
            "cat": "ring",
            "amount": 1,
            "rarity": "rare",
            "price": 300
        }
    }
}
print("=== Player Inventory System ===")
print()
print("=== Alice's Inventory ===")
get_stat(players['alice'])
print("=== Transaction: Alice gives Bob 2 potions ===")
players["bob"].update({'potion': dict(players["alice"]['potion'])})
players["bob"]['potion']['amount'] = 2
players["alice"]['potion']['amount'] -= 2
print("Transaction successful!")
print()
print("=== Updated Inventories ===")
print(f"Alice potions: {players['alice']['potion']['amount']}")
print(f"Bob potions: {players['bob']['potion']['amount']}")
print()
print("=== Inventory Analytics ===")
alice_worth = calculate_worth(players['alice'])
bob_worth = calculate_worth(players['bob'])
if alice_worth > bob_worth:
    print(f"Most valuable player: Alice ({alice_worth} gold)")
else:
    print(f"Most valuable player: Bob ({bob_worth} gold)")

alice_items = calculate_items(players['alice'])
bob_items = calculate_items(players['bob'])
if alice_items > bob_items:
    print(f"Most items: Alice ({alice_items} items)")
else:
    print(f"Most items: bob ({bob_items})")
rare_items = get_rare(players)
list_len = len(rare_items)
counter = 1
print("Rarest items:", end=' ')
for item in rare_items:
    print(item, end='')
    if (counter != list_len):
        print(", ", end='')
    counter += 1
print()
