from operator import itemgetter

with open("day02/input.txt", "r") as file:
    f = file.read()


def calculate_distance(program: list, waypoints: list) -> int:
    robot_waypoints = waypoints.copy()
    distance_traveled = 0

    for target in program:
        distance_to_target = robot_waypoints.index(target, 1)
        distance_traveled+=distance_to_target
        robot_waypoints = robot_waypoints[distance_to_target:]
        robot_waypoints.extend(waypoints)

    return distance_traveled

waypoints = list("roygbv")
waypoints.extend(waypoints)
program = list(f)
distance_traveled = calculate_distance(program, waypoints)
print(distance_traveled)

# Order program by index

program_distances = [{"target": target, "indices": waypoints.index(target, 1)} for target in program]
sorted_program_distances = sorted(program_distances, key=lambda x: x["indices"], reverse=True)
new_program = [sorted_distance["target"] for sorted_distance in sorted_program_distances]
new_distance_traveled = calculate_distance(new_program, waypoints)
print(new_distance_traveled)
