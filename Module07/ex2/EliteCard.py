from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


def my_len(lista):
    count = 0
    for _ in lista:
        count += 1
    return count


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int, mana: int, defence: int):
        Card.__init__(self, name, cost, rarity)
        self.attack_power = attack
        self.health = health
        self.mana = mana
        self.defence = defence

    def play(self, game_state: dict) -> dict:
        _ = game_state
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': 'game started'
        }

    def attack(self, target) -> dict:
        return {
            'attacker': self.name,
            'target': target,
            'damage': self.attack_power,
            'combat_type': 'melee'
        }

    def defend(self, incoming_damage: int) -> dict:
        if self.defence >= incoming_damage:
            damage_blocked = incoming_damage
            damage_taken = 0
        else:
            damage_blocked = self.defence
            damage_taken = incoming_damage - self.defence

        self.health -= damage_taken
        self.defence -= damage_blocked
        return {
            'defender': self.name,
            'damage_taken': damage_taken,
            'damage_blocked': damage_blocked,
            'still_alive': self.health > 0
        }

    def get_combat_stats(self) -> dict:
        return {
            'attack_power': self.attack_power,
            'health': self.health
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        mana_cost = my_len(targets) * 2
        if self.mana < mana_cost:
            return {'error': 'Not enough mana to cast spell'}
        self.mana -= mana_cost
        return {
            'caster': self.name,
            'spell': spell_name,
            'targets': targets,
            'mana_used': mana_cost
        }

    def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {
            'channeled': amount,
            'total_mana': self.mana
        }

    def get_magic_stats(self) -> dict:
        return {
            'current_mana': self.mana
        }
