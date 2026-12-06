# Pseudocode
#
# with open("day_6_input.md") as file:
#   light_lines = file.read().splitlines()
#
# def build_lights_dictionary(light_lines):
#
#   lights = {}
#
#   for line in light_lines:
#     light_id, connection_list = line.split("-")
#     connections = connection_list.split(",")
#
#     add light_id and its connections to lights
#     add reverse connections
#
#   return lights
#
# def reconstruct_grid(lights):
#
#   find corner lights (exactly two connections)
#
#   start = starting corner
#   first_row = [start]
#
#   previous = None
#   current = start
#
#   while True:
#     find the next connection that isn't the previous light and has fewer than 4 connections
#
#     first_row.append(next_light)
#
#     if next_light in corners:
#       break
#
#     update previous and current
#
#   bottom_corners = corners - {first_row[0], first_row[-1]}
#   grid = [first_row]
#   visited = set(first_row)
#
#   while grid[-1][0] not in bottom_corners:
#     new_row = []
#
#     for light_id in grid[-1]:
#       find an unvisited connection
#       add it to new_row
#       mark it as visited
#
#     grid.append(new_row)
#
#   return grid
#
# def find_middle_light(grid):
#
#   middle = len(grid) // 2
#   return grid[middle][middle]
#
# def find_light_positions(grid):
#
#   positions = {}
#
#   for row, lights in enumerate(grid):
#     for col, light_id in enumerate(lights):
#       positions[light_id] = (row, col)
#
#   return positions
#
# def find_transformed_coordinates(positions, known_coordinates, target_light):
#
#   get the grid positions of lights 1, 2, and 3
#
#   set up two linear equations using the reference lights
#   use Cramer's Rule to find two ratios
#
#   get the actual coordinates of lights 1, 2, and 3
#
#   apply the ratios to get the target's actual coordinates
#
#   return target_x, target_y
#
# def solve(light_lines):
#
#   lights = build_lights_dictionary(light_lines)
#   grid = reconstruct_grid(lights)
#
#   part_one = find_middle_light(grid)
#   positions = find_light_positions(grid)
#
#   known_coordinates = {
#     "1": (47, 30),
#     "2": (29, 59),
#     "3": (56, 35),
#   }
#
#   part_two = find_transformed_coordinates(positions, known_coordinates, "2026")
#
#   return part_one, part_two
#
# print("Part One:", part_one)
# print("Part Two:", f"{part_two[0]},{part_two[1]}")
