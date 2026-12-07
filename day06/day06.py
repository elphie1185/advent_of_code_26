def get_unique_light_ids(lights: dict[str, list]) -> set:
    return {
        light_id
        for k, v in lights.items()
        for light_id in [k, *v]
    }

def get_n_connections(unique_light_ids: set, instructions: dict[str, list]):
    all_id_connections = {}
    for id in unique_light_ids:
        id_connections = []
        for k, v in instructions.items():
            if id == k:
                id_connections.extend(v)
            if str(id) in v:
                id_connections.append(k)
        all_id_connections[id] = id_connections

    return all_id_connections

with open("day06/input.txt", "r") as file:
    lights_instructions = list(file.read().splitlines())

instructions = {
        instruction.split("-")[0]:  instruction.split("-")[1].split(",")
        for instruction in lights_instructions
}

unique_light_ids = get_unique_light_ids(instructions)

light_id_connections = get_n_connections(unique_light_ids, instructions)
sorted_connections = dict(sorted(light_id_connections.items(), key=lambda item: len(item[1]), reverse=True))
print(next(iter(sorted_connections)))
