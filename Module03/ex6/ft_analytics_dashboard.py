#!/usr/bin/python3

my_data = {
  'players': {
    'alice':   {'score': 2300,
                'achievements': ('first_kill', 'level_10', 'king_slayer',
                                 'Explorer', 'Grandmaster'),
                'active': 'north'},

    'bob':     {'score': 1800,
                'achievements': ('Ace', 'Grandmaster',
                                 'Treasure_Hunter', 'Explorer'),
                'active': 'east'},

    'charlie': {'score': 2150,
                'achievements': ('first_kill', 'level_10', 'king_slayer',
                                 'Ace', 'Grandmaster', 'Treasure_Hunter',
                                 'Explorer', 'Sharp_shooter'),
                'active': 'central'},


    'diana':   {'score': 2050,
                'achievements': ('Ace', 'Grandmaster'),
                'active': False},
  }
}
print("=== Game Analytics Dashboard ===")
print()
print("=== List Comprehension Examples ===")


"""========================================"""

doubled_scores = [value['score'] * 2 for
                  key, value in my_data['players'].items()]

high_scorers = [key for key, value in my_data['players'].items()
                if value['score'] > 2000]

active_players = [key for key, value in my_data['players'].items()
                  if value['active']]

print(f'High scorers (>2000): {high_scorers}')
print(f"Scores doubled: {doubled_scores}")
print(f"Active players: {active_players}")
print()


"""========================================"""

print("=== Dict Comprehension Examples ===")
player_scores = {key: value['score'] for key, value
                 in my_data['players'].items()}

achievements_count = {key: len(value['achievements'])
                      for key, value in my_data['players'].items()}

score_categories = {
    'high': sum(1 for s in player_scores.values() if s >= 2200),
    'medium': sum(1 for s in player_scores.values() if 2000 <= s < 2200),
    'low': sum(1 for s in player_scores.values() if s < 2000)
}
print(f"Player scores: {player_scores}")
print(f"Score categories: {score_categories}")
print(f"Achievement counts: {achievements_count}")
print()


"""========================================"""

print("=== Set Comprehension Examples ===")
unique_players = {key for key, value in my_data['players'].items()}
unique_achievements = {
    elem
    for key, value in my_data['players'].items()
    for elem in value['achievements']
}
active_regions = {
    player['active']
    for _, player in my_data['players'].items()
    if player['active']
}


print(f"Unique players: {unique_players}")
print(f"Unique achievements: {unique_achievements}")
print(f"Active regions: {active_regions}")
print()

"""========================================"""

print("=== Combined Analysis ===")
total_players = len(my_data['players'])
total_unique_achievements = len(unique_achievements)
all_scores = [
    value['score'] for key, value in my_data['players'].items()
]
average_score = float(sum(all_scores) / len(all_scores))
print("Total players:", total_players)
print("Total unique achievements:", total_unique_achievements)
print(f"Average score: {average_score:.1f}")
maxed = max(all_scores)
for key, info in my_data['players'].items():
    if (info['score'] == maxed):
        print(f"top contributor: {key} - {maxed} points"
              f" {len(info['achievements'])} achievements")
