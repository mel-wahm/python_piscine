from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int,
                 rarity: str, attack: int,
                 defense: int, rating: int = 1200, id: str = 'default_id'):
        super().__init__(name, cost, rarity)
        self.attacking = attack
        self.defense = defense
        self.wins = 0
        self.losses = 0
        self.rating = rating
        self.id = id

    def play(self, game_state: dict) -> dict:
        _ = game_state
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'attack': self.attacking,
            'defense': self.defense
        }

    def attack(self, target: str) -> dict:
        return {
            'attacker': self.name,
            'target': target,
            'damage_dealt': self.attacking
        }

    def defend(self, incoming_damage: int) -> dict:
        damage_taken = incoming_damage - self.defense
        damage_taken = damage_taken if damage_taken > 0 else 0

        self.defense = self.defense - damage_taken\
            if self.defense > damage_taken else 0
        return {
            'defender': self.name,
            'incoming_damage': incoming_damage,
            'damage_taken': damage_taken
        }

    def get_combat_stats(self) -> dict:
        return {
            'attack': self.attacking,
            'defense': self.defense
        }

    def calculate_rating(self) -> int:
        return self.rating

    def get_rank_info(self) -> dict:
        return {
            'wins': self.wins,
            'losses': self.losses,
            'rating': self.rating
        }

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating += wins * 16

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        ral = self.rating - losses * 16
        self.rating = ral if ral > 0 else 0

    def get_tournament_stats(self) -> dict:
        return {
            'name': self.name,
            'wins': self.wins,
            'losses': self.losses,
            'rating': self.rating
        }
