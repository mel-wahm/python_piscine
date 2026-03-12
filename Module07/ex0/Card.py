from abc import ABC, abstractmethod
from typing import Dict


def remove_tag(string):
    for i in range(len(string)):
        if string[i:i + 4] == "Card":
            return string[:i]
    return string


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str):
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def play(self, game_state: Dict) -> Dict:
        pass

    def get_card_info(self) -> Dict:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity,
            'type': remove_tag(self.__class__.__name__)
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
