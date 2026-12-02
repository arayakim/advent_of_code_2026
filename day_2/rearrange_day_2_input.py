with open("day_2_input.md") as file:
    instructions = file.read().strip()

colors = "rvbgyo"

new_instructions = ""

for color in colors:
    new_instructions += color * instructions.count(color)

with open("new_day_2_input.md", "w") as file:
    file.write(new_instructions)
