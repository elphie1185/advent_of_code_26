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

# Part 1 - Find coordinates for known location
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

# Part 2 - Calculate coordinates for non-references
REFERENCE_FINDER = {
    " from ": get_anchor_id, 
    " is between ": get_references_id,
}

def anchor_in_instructions(anchor_id: str, instruction: str) -> bool:
    return anchor_id in instruction

def find_instruction_by_reference(
    target_id: str,
    used_instructions: list[str],
    all_instructions: list[str] = location_instructions,
) -> str | None:
    """Find an unused instruction where target_id appears on the right (reference) side."""
    for instruction in all_instructions:
        if instruction not in used_instructions:
            split_inst = split_instruction_text(instruction)
            if target_id in split_inst[1:]:
                return instruction
    return None

def find_instruction_by_anchor(
    target_id: str,
    used_instructions: list[str],
    all_instructions: list[str] = location_instructions,
) -> str | None:
    """Find an unused instruction where target_id appears on the left (anchor) side."""
    for instruction in all_instructions:
        if instruction not in used_instructions:
            split_inst = split_instruction_text(instruction)
            if target_id == get_anchor_id(split_inst):
                return instruction
    return None


def get_references_when_reference(instruction: str, target_id: str) -> list[str]:
    """Get needed IDs when target_id is on the RIGHT (reference) side."""
    split_instructions = split_instruction_text(instruction)
    anchor_id = get_anchor_id(split_instructions)

    if " from " in instruction:
        return [anchor_id]
    if " is between " in instruction:
        other_refs = [ref for ref in get_references_id(split_instructions) if ref != target_id]
        return [anchor_id] + other_refs

    return []


def get_references_when_anchor(instruction: str) -> list[str]:
    """Get needed IDs when target_id is on the LEFT (anchor) side."""
    split_instructions = split_instruction_text(instruction)

    if " from " in instruction:
        return [get_reference_id(split_instructions)]
    if " is between " in instruction:
        return get_references_id(split_instructions)

    return []

def get_reverse_from(
    split_instructions: list[str], anchor_coordinates: dict
) -> tuple[str, tuple] | None:
    anchor_id = get_anchor_id(split_instructions)
    reference_id = get_reference_id(split_instructions)
    
    if anchor_id in anchor_coordinates and reference_id not in anchor_coordinates:
        anchor_coords = anchor_coordinates[anchor_id]
        rel_coords = get_relative_location(split_instructions)
        # Reverse of (ref + rel = anchor) is (anchor - rel = ref)
        return reference_id, tuple(a - r for a, r in zip(anchor_coords, rel_coords))
    return None

def get_reverse_between(
    split_instructions: list[str], anchor_coordinates: dict
) -> tuple[str, tuple] | None:
    anchor_id = get_anchor_id(split_instructions)
    ref_1, ref_2 = get_references_id(split_instructions)

    if anchor_id in anchor_coordinates:
        anchor_coords = anchor_coordinates[anchor_id]
        # Reverse of ((ref_1 + ref_2) / 2 = anchor) is (2 * anchor - known_ref = unknown_ref)
        if ref_1 in anchor_coordinates and ref_2 not in anchor_coordinates:
            c1 = anchor_coordinates[ref_1]
            return ref_2, tuple((2 * a) - r1 for a, r1 in zip(anchor_coords, c1))
        if ref_2 in anchor_coordinates and ref_1 not in anchor_coordinates:
            c2 = anchor_coordinates[ref_2]
            return ref_1, tuple((2 * a) - r2 for a, r2 in zip(anchor_coords, c2))
    return None

REVERSE_OPERATIONS = {
    " from ": get_reverse_from,
    " is between ": get_reverse_between,
}

# Same while-loop structure as Part 1!
while "X" not in anchor_coordinates:
    seen_anchors = len(anchor_coordinates)

    for instruction in location_instructions:
        split_instructions = split_instruction_text(instruction)
        anchor_id = get_anchor_id(split_instructions)

        # In Part 2, if the left-hand anchor is unknown, try solving forward with Part 1's OPERATIONS
        if anchor_id not in anchor_coordinates:
            for keyword, func in OPERATIONS.items():
                if keyword in instruction:
                    coords = func(split_instructions, anchor_coordinates)
                    if coords is not None:
                        anchor_coordinates[anchor_id] = coords
                        break
            continue

        # Otherwise, the left-hand anchor IS known -> solve the missing reference with REVERSE_OPERATIONS
        for keyword, func in REVERSE_OPERATIONS.items():
            if keyword in instruction:
                result = func(split_instructions, anchor_coordinates)
                if result is not None:
                    ref_id, coords = result
                    anchor_coordinates[ref_id] = coords
                    break

    if len(anchor_coordinates) == seen_anchors:
        break

print("X coordinates:", anchor_coordinates.get("X"))

print("\n--- Lines containing X ---")
for line in location_instructions:
    if "x" in line.lower():
        print(repr(line))

print("\n--- Unsolved lines ---")
for line in location_instructions:
    tokens = [t for t in line.split(" ") if t.isupper() and t not in anchor_coordinates]
    if tokens:
        print(repr(line), "-> Missing:", tokens)

