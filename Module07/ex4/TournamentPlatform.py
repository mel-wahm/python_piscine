from ex4.TournamentCard import TournamentCard
from ex1 import my_len


class TournamentPlatform:
    def __init__(self):
        self.cards = {}
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        if card.id in self.cards:
            return f"ID {card.id} is already taken, please choose another ID"
        self.cards[card.id] = card
        return card.id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        if card1_id not in self.cards or card2_id not in self.cards:
            return {"Error": "One or both the cards are not registered."}

        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]

        card1_damage = card1.attacking - card2.defense
        card2_damage = card2.attacking - card1.defense

        if card1_damage > card2_damage:
            winner = card1
            loser = card2

        elif card2_damage > card1_damage:
            winner = card2
            loser = card1

        if card1_damage == card2_damage:
            return {
                'winner': 'there are no winners',
                'loser': 'there are no losers',
            }
        winner.update_wins(1)
        loser.update_losses(1)
        self.matches_played += 1

        return {
            'winner': winner.id,
            'loser': loser.id,
            'winner_rating': winner.rating,
            'loser_rating': loser.rating
        }

    def get_leaderboard(self) -> list:
        lb = []
        for card in self.cards.values():
            lb += [card]

        i = 0

        while i < my_len(lb) - 1:
            j = i + 1
            while j < my_len(lb):
                if lb[i].rating < lb[j].rating:
                    lb[i], lb[j] = lb[j], lb[i]
                j += 1
            i += 1

        return lb

    def generate_tournament_report(self) -> dict:
        total = 0
        avg = 0
        for card in self.cards.values():
            total += card.rating

        if self.cards:
            avg = total / my_len(self.cards)

        return {
            'total_cards': my_len(self.cards),
            'matches_played': self.matches_played,
            'avg_rating': int(avg),
            'platform_status': 'active' if self.cards else 'not active'

        }
