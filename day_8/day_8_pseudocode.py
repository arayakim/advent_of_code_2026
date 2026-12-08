# Pseudocode
#
# from math import isqrt
#
# with open("day_8_input.md") as file:
#   seed, password_start, password_length = file.read().splitlines()
#
#   remove labels from seed, password_start, and password_length
#   convert password_start and password_length to integers
#
# def get_character(seed, position):
#
#   while position is beyond the seed:
#
#     distance from end of seed = position - len(seed)
#
#     calculate which step added the character using the distance
#
#     if the calculated step is too small:
#       step += 1
#
#     calculate the string length before that step
#
#     calculate the character's original position in the previous string
#
#   return the character from the seed
#
# def get_password(seed, password_start, password_length):
#
#   add 100000000000000 to password_start  # Part 2 only
#
#   password = ""
#
#   for position in range(password_start, password_start + password_length):
#     find the character at that position
#     add the character to password
#
#   return password
#
# print(get_password(seed, password_start, password_length))
