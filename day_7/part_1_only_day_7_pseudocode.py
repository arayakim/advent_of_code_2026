# Pseudocode
#
# with open("day_7_input.md") as file:
#   location_lines = file.read().splitlines()
#
# def build_locations_dictionary(location_lines):
#
#   locations = {}
#
#   for line in location_lines:
#
#     separate the location name from its instruction
#
#     if instruction gives absolute coordinates:
#       store the location and its coordinates
#
#     elif instruction gives relative coordinates:
#       store the location, reference location, and offset
#
#     elif instruction says between two locations:
#       store the location and the two reference locations
#
#   return locations
#
# def resolve_locations(locations):
#
#   coordinates = {}
#
#   repeat until SHOVEL has coordinates:
#
#     made_progress = False
#
#     for each location and its instruction:
#
#       if location already has coordinates:
#         continue
#
#       if instruction gives absolute coordinates:
#         assign its coordinates
#
#         made_progress = True
#
#       elif instruction gives relative coordinates:
#
#         if reference location has coordinates:
#           add the offsets to the reference coordinates
#           assign the resulting coordinates
#
#           made_progress = True
#
#       elif instruction says between two locations:
#
#         if both reference locations have coordinates:
#           calculate the midpoint of their coordinates
#           assign the resulting coordinates
#
#           made_progress = True
#
#     if no new locations were resolved:
#       stop because no further progress is possible
#
#   return coordinates
#
# def find_shovel_coordinates(coordinates):
#
#   return coordinates["SHOVEL"]
#
# def solve(location_lines):
#
#   locations = build_locations_dictionary(location_lines)
#   coordinates = resolve_locations(locations)
#   shovel = find_shovel_coordinates(coordinates)
#
#   return shovel
#
# print("SHOVEL:", solve(location_lines))
