import math

def get_id_to_connection(instruction: str) -> tuple[str, list[str]]:
    id_and_connections = instruction.split("-")
    light_id = id_and_connections[0]
    connections = id_and_connections[1].split(",")

    return light_id, connections

def get_mapped_lights(instructions: list[str]) -> dict[str, list[str]]:
    mapped_lights = {}
    for instruction in instructions:
        light_id, connections = get_id_to_connection(instruction)
        for connected_light in connections:
            if light_id not in mapped_lights:
                mapped_lights[light_id] = []
            if connected_light not in mapped_lights:
                mapped_lights[connected_light] = []
            mapped_lights[light_id].append(connected_light)
            mapped_lights[connected_light].append(light_id)

    return mapped_lights

def get_corners(mapped_lights: dict[str, list[str]]) -> list[str]:
    return [
        k
        for k, v in mapped_lights.items()
        if len(v) == 2
    ]

def get_grid_dimension(mapped_lights: dict[str, list[str]]) -> int:
    return int(math.sqrt(len(mapped_lights)))

def build_first_row(
        first_row: list[str],
        grid_dimension: int,
        mapped_lights: dict[str, list[str]],
        corners: list[str],
        placed_lights: set
    ) -> tuple:

    first_row[0] = corners[0]
    first_row[1] = mapped_lights[corners[0]][0]

    for i in range(2, grid_dimension):
        last_in_row = first_row[i-1]
        for candidate in mapped_lights[last_in_row]:
            if candidate not in placed_lights and len(mapped_lights[candidate]) <= 3:
                first_row[i] = candidate
                placed_lights.add(candidate)

    return first_row, placed_lights

def build_remaining_rows(
        mapped_lights: dict[str, list[str]],
        lights_grid: list[list[str]],
        grid_dimension: int,
        placed_lights: set
    ) -> list[list[str]]:
    for i in range(1, grid_dimension):
        for j in range(grid_dimension):
            above_neighbor = lights_grid[i - 1][j]
            for candidate in mapped_lights[above_neighbor]:
                if candidate not in placed_lights:
                    lights_grid[i][j] = candidate
                    placed_lights.add(candidate)

    return lights_grid


def build_grid(mapped_lights: dict[str, list[str]], grid_dimension: int) -> list[list[str]]:
    lights_grid = [
      ["" for _ in range(grid_dimension)] for _ in range(grid_dimension)
    ]
    placed = set()
    corners = get_corners(mapped_lights)

    placed.update([corners[0], mapped_lights[corners[0]][0]])
    lights_grid[0], placed = build_first_row(lights_grid[0], grid_dimension, mapped_lights, corners, placed)
    lights_grid = build_remaining_rows(mapped_lights, lights_grid, grid_dimension, placed)

    return lights_grid


# Code
with open("day06/input.txt", "r") as file:
    lights_instructions = list(file.read().splitlines())

# Part 1: light in the middle
mapped_lights = get_mapped_lights(lights_instructions)
grid_dimension = get_grid_dimension(mapped_lights)
grid = build_grid(mapped_lights, grid_dimension)
print(grid[grid_dimension//2][grid_dimension//2])
print(grid_dimension)

# Part 2: rotate
def get_coord(target: str, grid: list[list[str]]) -> tuple:
    return next(
        (r, c)
        for r, row in enumerate(grid)
        for c, val in enumerate(row)
        if val == target
    )

def rotate_grid(grid: list[list[str]]) -> list[list[str]]:
    return [list(reversed(row)) for row in zip(*grid)]

def all_grid_layouts(grid: list[list[str]]) -> list[list[list[str]]]:
    orientations = []
    current = grid
    for _ in range(4):
        orientations.append(current)
        orientations.append([list(reversed(row)) for row in current])
        current = rotate_grid(current)
    return orientations

def get_2026_coordinate(grid: list[list[str]]) -> tuple:
    while grid[47][30] != '1':
        grid = rotate_grid(grid)
    return get_coord('2026', grid)

anchors = {
    '1': (47,30),
    '2': (29,59),
    '3': (56,35),
}

for grid_layout in all_grid_layouts(grid):
    anchor_id, (anchor_x, anchor_y) = next(iter(anchors.items()))
    grid_x, grid_y = get_coord(anchor_id, grid_layout)
    dx = anchor_x - grid_x
    dy = anchor_y - grid_y

    if all(
            (get_coord(light_id, grid_layout)[0] + dx,
             get_coord(light_id, grid_layout)[1] + dy) == (anchor_x, anchor_y)
            for light_id, (anchor_x, anchor_y) in anchors.items()
        ):
        x, y = get_coord('2026', grid_layout)

        print((x + dx, y + dy))