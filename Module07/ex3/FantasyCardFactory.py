from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.Deck import Deck
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory
from typing import Union
from random import choice


class FantasyCardFactory(CardFactory):
    def __init__(self):
        self.cards = []

    def create_creature(self, name_or_power: Union[str, int]) -> Card:
        if 'dragon' == name_or_power or name_or_power == 5:
            card = CreatureCard('Fire Dragon', 5, 'Rare', 100, 50)
            self.cards += [card]
            return card

        else:
            card = CreatureCard('Goblin Warrior', 2, 'Very rare', 125, 70)
            self.cards += [card]
            return card

    def create_spell(self, name_or_power: Union[str, int]) -> Card:
        card = SpellCard("Lightning Bolt", 3, 'Legendary', 'Deadly')
        self.cards += [card]
        return card

    def create_artifact(self, name_or_power: Union[str, int]) -> Card:
        card = ArtifactCard("Mana Ring", 5, "Available", 70, "Moderate")
        self.cards += [card]
        return card

    def create_themed_deck(self, size: int) -> dict:
        available_cards = ["dragon", "goblin", "fireball", "mana_ring"]
        new_deck = Deck()
        _ = 0
        while _ < size:
            chosen = choice(available_cards)
            if chosen == "dragon" or chosen == "goblin":
                new_deck.add_card(self.create_creature(chosen))
            elif chosen == "fireball":
                new_deck.add_card(self.create_spell(chosen))
            elif chosen == "mana_ring":
                new_deck.add_card(self.create_artifact(chosen))
            _ += 1

        return {
            'deck': new_deck,
            'stats': new_deck.get_deck_stats()
        }

    def get_supported_types(self) -> dict:
        return {
            'creatures': ['dragon', 'goblin'],
            'spells': ['fireball'],
            'artifacts': ['mana_ring']
        }
