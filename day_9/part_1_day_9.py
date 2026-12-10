from day_9_data import shapes, opposites, directions, print_times


def get_total_print_time(grid):
    height = len(grid)
    width = len(grid[0])

    possible_shapes = {}

    for row in range(height):
        for col in range(width):
            tile = grid[row][col]

            if tile == "#":
                continue

            if tile == ".":
                possible_shapes[(row, col)] = set(shapes)
            else:
                possible_shapes[(row, col)] = {tile}

    changed = True

    while changed:
        changed = False
        updated_shapes = {}

        for (row, col), candidates in possible_shapes.items():
            remaining_shapes = set()

            for shape in candidates:
                valid = True

                for direction, (dr, dc) in directions.items():
                    neighbor_row = row + dr
                    neighbor_col = col + dc

                    connects = direction in shapes[shape]

                    if not (
                        0 <= neighbor_row < height
                        and 0 <= neighbor_col < width
                    ):
                        if connects:
                            valid = False
                            break

                        continue

                    if grid[neighbor_row][neighbor_col] == "#":
                        if connects:
                            valid = False
                            break

                        continue

                    neighbor_candidates = possible_shapes[
                        (neighbor_row, neighbor_col)
                    ]

                    matching_connection = any(
                        (opposites[direction] in shapes[neighbor_shape])
                        == connects
                        for neighbor_shape in neighbor_candidates
                    )

                    if not matching_connection:
                        valid = False
                        break

                if valid:
                    remaining_shapes.add(shape)

            updated_shapes[(row, col)] = remaining_shapes

            if remaining_shapes != candidates:
                changed = True

        possible_shapes = updated_shapes

    total = 0

    for (row, col), candidates in possible_shapes.items():
        if len(candidates) != 1:
            continue

        shape = next(iter(candidates))

        position_factor = 1 + row + (1000 * col)

        total += print_times[shape] * position_factor

    return total


with open("day_9_input.md") as file:
    grid = [
        line.strip()
        for line in file
        if line.strip()
        and set(line.strip()) <= set(".#|-F7LJ")
    ]

print(get_total_print_time(grid))
