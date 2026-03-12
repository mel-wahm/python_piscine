#!/usr/bin/python3

import alchemy

print("=== Sacred Scroll Mastery ===")
print()

print("Testing direct module access:")
print("alchemy.elements.create_fire(): ", end="")
print(alchemy.elements.create_fire())
print("alchemy.elements.create_water(): ", end="")
print(alchemy.elements.create_water())
print("alchemy.elements.create_earth(): ", end="")
print(alchemy.elements.create_earth())
print("alchemy.elements.create_air(): ", end="")
print(alchemy.elements.create_air())
print()

print("Testing package-level access (controlled by __init__.py):")
print("alchemy.create_fire():", end=" ")
try:
    print(alchemy.create_fire())
except AttributeError:
    print("alchemy.create_fire(): AttributeError - not exposed")

print("alchemy.create_water():", end=" ")
try:
    print(alchemy.create_water())
except AttributeError:
    print("alchemy.create_water(): AttributeError - not exposed")

try:
    print(alchemy.create_earth())
except AttributeError:
    print("alchemy.create_earth(): AttributeError - not exposed")

try:
    print(alchemy.create_air())
except AttributeError:
    print("alchemy.create_air(): AttributeError - not exposed")
print()

print("Package metadata:")
print("Version:", alchemy.__version__)
print("Author:", alchemy.__author__)
