def get_square_count(grid):
    square_count = 0
    for row_index, row in enumerate(grid):
        for column_index, _ in enumerate(row):
            square_size = 1
            while row_index + square_size < len(grid) and column_index + square_size < len(row):
                if grid[row_index][column_index] == "#" and grid[row_index][column_index + square_size] == "#" and grid[row_index +  square_size][column_index] == "#" and grid[row_index +  square_size][column_index +  square_size] == "#":
                    square_count += 1
                square_size += 1
    return square_count

def get_rotated_square_count(grid):
    square_count = 0
    counted_squares = set()
    coordinates = []  # gonna store hashtag positions as tuples

    for row_index, row in enumerate(grid):
        for column_index, character in enumerate(row):
            if character == "#":
                coordinates.append((row_index, column_index))

    coordinate_set = set(coordinates) # (look at me, using sets for fast lookup)

    for i, first_coordinate in enumerate(coordinates):
        for second_coordinate in coordinates[i + 1:]:
            first_row, first_column = first_coordinate
            second_row, second_column = second_coordinate

            vertical_distance = second_row - first_row
            horizontal_distance = second_column - first_column

            rotated_offsets = [
                (-horizontal_distance, vertical_distance),
                (horizontal_distance, -vertical_distance)
            ]

            for row_offset, column_offset in rotated_offsets:
                # using the rotated distance to find the other two corners
                third_coordinate = (
                    first_row + row_offset,
                    first_column + column_offset
                )
                fourth_coordinate = (
                    second_row + row_offset,
                    second_column + column_offset
                )

                # check if both new corners have hashtags
                if third_coordinate in coordinate_set and fourth_coordinate in coordinate_set:
                    square = tuple(sorted((
                        first_coordinate,
                        second_coordinate,
                        third_coordinate,
                        fourth_coordinate
                    )))

                    if square not in counted_squares:
                        counted_squares.add(square)
                        square_count += 1

    return square_count

with open("day_3_input.md") as file: # prefix test1_ or test2_ to use the test_inputs
    grid = file.read().strip().splitlines()

print(get_square_count(grid), get_rotated_square_count(grid))
