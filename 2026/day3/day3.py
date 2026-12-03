from itertools import count
import itertools
import math

with open("2026/input.in") as f:
    data = f.readlines()
    grid = [list(line.strip()) for line in data]

def grid_to_map(grid):
    return {(y, x) for y, row in enumerate(grid) for x, cell in enumerate(row) if cell == '#'}

def difference(c1, c2):
    y1, x1 = c1
    y2, x2 = c2
    return (y2 - y1, x2 - x1)

def rotate(diff):
    y, x = diff
    return (-x, y)

map = grid_to_map(grid)
total = 0 
squares_p1 = set()
squares_p2 = set()
for a,b in itertools.combinations(map, 2):
    vector = difference(a, b)
    c = (b[0] + rotate(vector)[0], b[1] + rotate(vector)[1])
    d = (c[0] + rotate(rotate(vector))[0], c[1] + rotate(rotate(vector))[1])
    if c in map and d in map:
        #print(f"Found square: {a}, {b}, {c}, {d}")
        squares_p2.add(tuple(sorted((a, b, c, d))))
        if difference(a, b)[0] == 0 or difference(a, b)[1] == 0:
            squares_p1.add(tuple(sorted((a, b, c, d))))
print(f"Total squares found p1: {len(squares_p1)}")
print(f"Total squares found p2: {len(squares_p2)}")

# Part 2 in one line
print(len({tuple(sorted((a, b, c, d))) for a,b in itertools.combinations(map, 2) if (c := (b[0] + -b[1] + a[1], b[1] + b[0] - a[0])) in map and (d := (a[0] + -b[1] + a[1], a[1] + b[0] - a[0])) in map}))
