#!/usr/bin/python3

import sys

print("=== Player Score Analytics ===")
if not len(sys.argv) - 1:
    print("No scores provided. Usage: python3"
          " ft_score_analytics.py <score1> <score2> ...")
else:
    all_args = sys.argv[1:]
    pa = []
    for arg in all_args:
        try:
            pa += [int(arg)]
        except ValueError:
            print(f"{arg} is not a number")

if len(pa):
    print("Scores processed:", pa)
    print("Total players:", len(pa))
    print("Total score:", sum(pa))
    print(f"Average score: {sum(pa) / len(pa):.2f}")
    print("High score:", max(pa))
    print("Low score:", min(pa))
    print("Score range:", max(pa) - min(pa))
