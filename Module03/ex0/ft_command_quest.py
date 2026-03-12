#!/usr/bin/python3

import sys

my_args = sys.argv[1:]

print("=== Command Quest ===")
if not len(my_args):
    print("No arguments provided!")
    print(f"Program name: {sys.argv[0]}")
    print(f"Total arguments: {len(sys.argv)}")
else:
    print(f"Program name: {sys.argv[0]}")
    print(f"Arguments received: {len(my_args)}")
    i = 1
    my_len = len(sys.argv)
    while i < my_len:
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1
    print(f"Total arguments: {my_len}")
