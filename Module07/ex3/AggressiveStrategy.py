from typing import Dict

from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        enemies = []
        others = []
        for target in available_targets:
            if "enemy" in target or "Enemy" in target:
                enemies += [target]
            else:
                others += [target]
        return enemies + others

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        actions: Dict = {
            "cards_played": [],
            "mana_used": 0,
            "targets_attacked": [],
            "damage_dealt": 0
        }
        for card in hand:
            if card.cost < 5:
                actions["cards_played"] += [card.name]
                actions["mana_used"] += card.cost
                actions["damage_dealt"] += card.cost

        if actions['damage_dealt']:
            actions["targets_attacked"] += self.prioritize_targets(battlefield)
        return actions
