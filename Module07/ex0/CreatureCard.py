from ex0.Card import Card
from typing import Dict


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int):
        Card.__init__(self, name, cost, rarity)
        self.attack = attack
        self.health = health

    def get_card_info(self) -> Dict:
        return {
            **Card.get_card_info(self),
            "attack": self.attack,
            "health": self.health
        }

    def play(self, game_state: Dict) -> Dict:
        _ = game_state
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': 'Creature summoned to battlefield'
        }

    def attack_target(self, target) -> Dict:
        return {
            'attacker': self.name,
            'target': target,
            'damage_dealt': self.attack if target else 0,
            'combat_resolved': bool(target)
        }
