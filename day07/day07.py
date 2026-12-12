def split_instruction_text(instruction: str) -> list[str]:
    return instruction.split(" ")

def get_anchor_id(split_instructions: list) -> str:
    return split_instructions[0]

def get_reference_id(split_instructions: list) -> str:
    return split_instructions[-1]

def get_references_id(split_instructions: list) -> list:
    # get the references for between operations
    return [split_instructions[-1], split_instructions[-3]]

def parse_coordinates(coord_str: str) -> tuple[int, ...]:
    return tuple(int(value) for value in coord_str.split(","))

def get_relative_location(split_instructions: list) -> tuple:
    rel_location_list = split_instructions[2].split(",")
    return tuple(int(value) for value in rel_location_list)


def get_coordinates_at(
    split_instructions: list[str], _: dict
) -> tuple | None:
    return parse_coordinates(split_instructions[-1])

def get_coordinates_from(
    split_instructions: list[str], anchor_coordinates: dict
) -> tuple | None:
    reference_id = split_instructions[-1]
    if reference_id in anchor_coordinates:
        ref_coords = anchor_coordinates[reference_id]
        rel_coords = parse_coordinates(split_instructions[2])
        return tuple(sum(x) for x in zip(ref_coords, rel_coords))
    
    return None

def get_coordinates_between(
    split_instructions: list[str], anchor_coordinates: dict
) -> tuple | None:
    ref_1, ref_2 = split_instructions[-1], split_instructions[-3]
    if ref_1 in anchor_coordinates and ref_2 in anchor_coordinates:
        c1, c2 = anchor_coordinates[ref_1], anchor_coordinates[ref_2]
        return tuple((a + b) / 2 for a, b in zip(c1, c2))
    
    return None

OPERATIONS = {
    " is at ": get_coordinates_at,
    " from ": get_coordinates_from, 
    " is between ": get_coordinates_between,
}

# code
with open("day07/input.txt", "r") as file:
    location_instructions = list(file.read().splitlines())

anchor_coordinates = {}

while True:
    seen_anchors = len(anchor_coordinates)
    
    for instruction in location_instructions:
        split_instructions = instruction.split(" ")
        anchor_id = split_instructions[0]
    
        if anchor_id in anchor_coordinates:
            continue
    
        for keyword, func in OPERATIONS.items():
            if keyword in instruction:
                coords = func(split_instructions, anchor_coordinates)
                
                if coords is not None:
                    anchor_coordinates[anchor_id] = coords
                    break
    if len(anchor_coordinates) == seen_anchors:
       break

print(anchor_coordinates.get("SHOVEL"))