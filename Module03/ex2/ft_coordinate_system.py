#!/usr/bin/python3


import math as m
import sys


def formula(point1, point2):
    """
    3D Euclidean distance formula: calculates
    the distance between two points
    """
    try:
        return (m.sqrt((point1[0]-point2[0])**2 +
                       (point1[1]-point2[1])**2 +
                       (point1[2]-point2[2])**2))
    except Exception as e:
        print(e)


def parsing(string):
    """
    Parse coordinate strings using split
    """
    point2 = string.split(',')
    result = []
    try:
        for var in point2:
            result += [int(var)]
        return (tuple(result))
    except ValueError as e:
        print("Error parsing coordinates: invalid literal "
              f"for int() with base 10: '{var}'")
        print(f"Error details - Type: {e.__class__.__name__}, "
              f"Args: {e.args}")


print("=== Game Coordinate System ===")
print()
point = sys.argv[1:]
flag = 1
try:
    point1 = tuple(int(x) for x in point)
except ValueError:
    print("Please enter only numbers")
    flag = 0


point0 = (0, 0, 0)
if (flag == 1 and len(point) == 3):
    print(f"Position created: {point1}")
    print(f"Distance between {point0} and {point1}: "
          f"{formula(point0, point1):.2f}")
    print()
else:
    print("Please enter three valid numbers")
    print()

string = "3,5,0"
print(f"Parsing coordinates: \"{string}\"")
point2 = parsing(string)


if point2:
    distance = formula(point0, point2)
    print(f"Parsed position: {point2}")
    print(f"Distance between {point0} and {point2}: "
          f"{distance:.1f}")
print()

string2 = "abc,def,ghi"
print("Parsing invalid coordinates:", f"\"{string2}\"")
parsing(string2)
print()

print("Unpacking demonstration:")
try:
    x, y, z = point2
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")
except Exception:
    print("not enough values to unpack")
