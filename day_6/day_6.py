from fractions import Fraction


def build_lights_dictionary(light_lines):
    lights = {}

    for line in light_lines:
        light_id, connection_list = line.split("-")
        connections = connection_list.split(",")

        if light_id not in lights:
            lights[light_id] = set()

        for connected_light in connections:
            lights[light_id].add(connected_light)

            if connected_light not in lights:
                lights[connected_light] = set()

            lights[connected_light].add(light_id)

    return lights


def reconstruct_grid(lights):
    corners = {light_id for light_id, connections in lights.items() if len(connections) == 2}

    start = next(iter(corners))
    first_row = [start]

    previous = None
    current = start

    while True:
        next_light = next(connection for connection in lights[current] if connection != previous and len(lights[connection]) < 4)

        first_row.append(next_light)

        if next_light in corners:
            break

        previous = current
        current = next_light

    bottom_corners = corners - {first_row[0], first_row[-1]}
    grid = [first_row]
    visited = set(first_row)

    while grid[-1][0] not in bottom_corners:
        new_row = []

        for light_id in grid[-1]:
            next_light = next(connection for connection in lights[light_id] if connection not in visited)

            new_row.append(next_light)
            visited.add(next_light)

        grid.append(new_row)

    return grid


def find_middle_light(grid):
    middle = len(grid) // 2
    return grid[middle][middle]


def find_light_positions(grid):
    positions = {}

    for row, lights in enumerate(grid):
        for col, light_id in enumerate(lights):
            positions[light_id] = (row, col)

    return positions


def find_transformed_coordinates(positions, known_coordinates, target_light):
    row_1, col_1 = positions["1"]
    row_2, col_2 = positions["2"]
    row_3, col_3 = positions["3"]

    # linear equations using the reference lights
    horizontal_2 = col_2 - col_1
    vertical_2 = row_2 - row_1

    horizontal_3 = col_3 - col_1
    vertical_3 = row_3 - row_1

    denominator = (
        horizontal_2 * vertical_3
        - horizontal_3 * vertical_2
    )

    target_row, target_col = positions[target_light]

    target_horizontal = target_col - col_1
    target_vertical = target_row - row_1

    # Cramer's Rule
    horizontal_ratio = Fraction(
        target_horizontal * vertical_3
        - horizontal_3 * target_vertical,
        denominator,
    )

    vertical_ratio = Fraction(
        horizontal_2 * target_vertical
        - target_horizontal * vertical_2,
        denominator,
    )

    x_1, y_1 = known_coordinates["1"]
    x_2, y_2 = known_coordinates["2"]
    x_3, y_3 = known_coordinates["3"]

    # applying the ratios
    target_x = (
        x_1
        + horizontal_ratio * (x_2 - x_1)
        + vertical_ratio * (x_3 - x_1)
    )

    target_y = (
        y_1
        + horizontal_ratio * (y_2 - y_1)
        + vertical_ratio * (y_3 - y_1)
    )

    return target_x, target_y


def solve(light_lines):
    lights = build_lights_dictionary(light_lines)
    grid = reconstruct_grid(lights)

    part_one = find_middle_light(grid)

    positions = find_light_positions(grid)

    known_coordinates = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    part_two = find_transformed_coordinates(
        positions,
        known_coordinates,
        "2026",
    )

    return part_one, part_two


with open("day_6_input.md") as file:
    light_lines = file.read().splitlines()

part_one, part_two = solve(light_lines)

print("Part One:", part_one)
print("Part Two:", f"{part_two[0]},{part_two[1]}")
