def calculate_distance(instructions):
    colors = "roygbv"
    current = 0
    total = 0

    for color in instructions:
        destination = colors.index(color)

        distance = (destination - current) % 6

        if distance == 0:
            distance = 6

        total += distance
        current = destination

    return total

with open("day_2_input.md") as file: #prefix 'new_' on day_2_input.md for the rearranged input
    instructions = file.read().strip()

print(calculate_distance(instructions))
print(len(instructions))
