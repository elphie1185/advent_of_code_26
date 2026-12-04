from itertools import combinations


with open("day03/input.txt", "r") as file:
    rows = file.read().splitlines()

#  Count the squares:
tree_coordinates = [
    (x, y)
    for y, row in enumerate(rows) 
    for x, val in enumerate(row) 
    if val == "#"
]

max_x = len(rows[0])
max_y = len(rows)

#  Get the number of squares
squares = 0

for x, y in tree_coordinates:
    for side_length in range(1, min(max_x - x, max_y - y)):
        if (
            ((x + side_length, y) in tree_coordinates) and 
            ((x, y + side_length) in tree_coordinates) and 
            ((x + side_length, y + side_length) in tree_coordinates)
        ):
            squares += 1

print(squares)

# Get the number of distorted squares
dist_squares = 0
for (x1, y1), (x2, y2) in combinations(tree_coordinates, 2):
    dx = x2 - x1
    dy = y2 - y1

    if (x1 - dy, y1 + dx) in tree_coordinates and (x2 - dy, y2 + dx) in tree_coordinates:
        dist_squares += 1

    if (x1 + dy, y1 - dx) in tree_coordinates and (x2 + dy, y2 - dx) in tree_coordinates:
        dist_squares += 1

print(dist_squares/4)
