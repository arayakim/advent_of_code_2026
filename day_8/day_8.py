from math import isqrt


def get_character(seed, position):
    while position > len(seed):
        distance = position - len(seed)

        step = (isqrt(1 + 8 * distance) - 1) // 2

        if step * (step + 1) // 2 < distance:
            step += 1

        previous_length = len(seed) + (step - 1) * step // 2

        position = 2 * step - (position - previous_length)

    return seed[position - 1]

def get_password(seed, password_start, password_length):
    password_start += 100000000000000 # remove this line for Part 1 answer

    password = ""

    for position in range(password_start, password_start + password_length):
        password += get_character(seed, position)

    return password

with open("day_8_input.md") as file:
    seed, password_start, password_length = file.read().splitlines()

seed = seed.split(": ")[1]
password_start = int(password_start.split(": ")[1])
password_length = int(password_length.split(": ")[1])

print(get_password(seed, password_start, password_length))
