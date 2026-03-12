from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy
from typing import Any


def my_len(itera: Any) -> int:
    i = 0
    for _ in itera:
        i += 1
    return i


class GameEngine:
    def __init__(self):
        self.turns_simulated = 0
        self.total_damage = 0
        self.cards_created = 0
        self.factory = None
        self.strategy = None

    def configure_engine(self,
                         factory: CardFactory, strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy
        print(f"Factory: {factory.__class__.__name__}")
        print(f"Strategy: {strategy.get_strategy_name()}")
        print(f"Available types: {factory.get_supported_types()}")

    def simulate_turn(self) -> dict:
        print("Simulating aggressive turn...")

        fac = self.factory
        hand_result = fac.create_themed_deck(3)
        hand = hand_result['deck'].deck_cards

        print(f"Hand: {[f'{card.name} ({card.cost})' for card in hand]}")
        print()
        actions = self.strategy.execute_turn(hand, ['Enemy Player'])

        self.total_damage = actions['damage_dealt']
        self.turns_simulated += 1
        self.cards_created = my_len(hand)

        print("Turn execution:")
        print(f"Strategy: {self.strategy.get_strategy_name()}")
        print(f"Actions: {actions}")

        return actions

    def get_engine_status(self) -> dict:
        return {
            "turns_simulated": self.turns_simulated,
            "strategy_used": self.strategy.get_strategy_name(),
            "total_damage": self.total_damage,
            "cards_created": self.cards_created
        }
