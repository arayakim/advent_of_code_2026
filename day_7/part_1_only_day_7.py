def build_locations_dictionary(location_lines):
    locations = {}
    for line in location_lines:
        location, instruction = line.split(" is ")

        if instruction.startswith("at "):
            coordinates = instruction.removeprefix("at ").split(",")
            coordinates = tuple(map(int, coordinates))
            locations[location] = coordinates

        elif " from " in instruction:
            offset, reference = instruction.split(" from ")
            offset = tuple(map(int, offset.split(",")))
            locations[location] = {
                "type": "relative",
                "offset": offset,
                "reference": reference
            }

        elif instruction.startswith("between "):
            first, second = instruction.removeprefix("between ").split(" and ")
            locations[location] = {
                "type": "between",
                "references": (first, second)
            }

    return locations

def resolve_locations(locations):
    coordinates = {}

    while "SHOVEL" not in coordinates:
        made_progress = False

        for location, instruction in locations.items():
            if location in coordinates:
                continue

            if isinstance(instruction, tuple):
                coordinates[location] = instruction
                made_progress = True

            elif instruction["type"] == "relative":
                reference = instruction["reference"]

                if reference in coordinates:
                    x, y = coordinates[reference]
                    offset_x, offset_y = instruction["offset"]

                    coordinates[location] = (
                        x + offset_x,
                        y + offset_y
                    )

                    made_progress = True

            elif instruction["type"] == "between":
                first, second = instruction["references"]

                if first in coordinates and second in coordinates:
                    x1, y1 = coordinates[first]
                    x2, y2 = coordinates[second]

                    coordinates[location] = (
                        (x1 + x2) // 2,
                        (y1 + y2) // 2
                    )

                    made_progress = True

        if not made_progress:
            break

    return coordinates

def find_shovel_coordinates(coordinates):
    return coordinates["SHOVEL"]

def solve(location_lines):
    locations = build_locations_dictionary(location_lines)
    coordinates = resolve_locations(locations)
    shovel = find_shovel_coordinates(coordinates)
    return shovel

with open("day_7_input.md") as file:
    location_lines = file.read().splitlines()

print("SHOVEL:", solve(location_lines))
