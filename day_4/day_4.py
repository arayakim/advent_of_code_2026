def get_total_required_instructions(barcode_list):
    running_total = 0

    for barcode in barcode_list:
        pattern_length = 1
        pattern_valid = False

        while not pattern_valid:
            pattern = [None] * pattern_length
            pattern_valid = True

            for index, color in enumerate(barcode):
                if color == "?":
                    continue

                pattern_index = index % pattern_length

                if pattern[pattern_index] is None:
                    pattern[pattern_index] = color
                elif pattern[pattern_index] != color:
                    pattern_valid = False
                    break

            if not pattern_valid:
                pattern_length += 1

        running_total += pattern_length

    return running_total


with open("new_day_4_input.md") as file: # prefix new_ to use the Part 2 input
    barcode_list = file.read().splitlines()

print(get_total_required_instructions(barcode_list))
