# Pseudocode
#
# from fractions import Fraction
#
# def build_equations(location_lines):
#
#   equations = []
#   locations = set()
#
#   for line in location_lines:
#     location, instruction = line.split(" is ", 1)
#     locations.add(location)
#
#     if instruction.startswith("at "):
#       x, y = map(int, instruction.removeprefix("at ").split(","))
#       add equation representing the location's absolute coordinates
#
#     elif " from " in instruction:
#       offset, reference = instruction.split(" from ")
#       dx, dy = map(int, offset.split(","))
#       locations.add(reference)
#       add equation representing the difference between the two locations
#
#     elif instruction.startswith("between "):
#       first, second = instruction.removeprefix("between ").split(" and ")
#       locations.update((first, second))
#       add equation representing the location as their midpoint
#
#   return equations, locations
#
# def solve_equations(equations, locations, target):
#
#   names = sorted(locations)
#   indexes = {name: i for i, name in enumerate(names)}
#   target_index = indexes[target]
#
#   rows = []
#
#   for coefficients, (x, y) in equations:
#     convert location names into their assigned indexes
#     combine coefficients with the same index
#     convert coefficients into Fractions
#     add the equation and coordinates to rows
#
#   pivot_columns = [] # for the variables I find pivots for
#   pivot_row = 0 # current index in rows
#
#   for column in range(len(names)):
#
#     find a row at or below pivot_row with a nonzero coefficient
#
#     if no row is found:
#       continue
#
#     swap the selected row with pivot_row
#
#     # divide the coefficients by pivot
#     divide the coordinates by pivot
#     rows[pivot_row] is now the pivot equation
#
#     # eliminate variable from every other row
#     subtract the pivot equation multiplied by the row's coefficient
#     remove coefficients that become zero
#     apply the same subtraction to x and y
#
#     pivot_columns.append(column)
#     pivot_row += 1
#
#     if pivot_row == len(rows):
#       break
#
#   find the row corresponding to the target's pivot column
#   extract the target's x and y coordinates
#
#   return int(x), int(y)
#
# def solve(location_lines):
#
#   equations, locations = build_equations(location_lines)
#   return solve_equations(equations, locations, "X") # or "SHOVEL" for Part 1
#
# with open("day_7_input.md") as file:
#   location_lines = file.read().splitlines()
#
# x, y = solve(location_lines)
# print(f"X: {x},{y}")
