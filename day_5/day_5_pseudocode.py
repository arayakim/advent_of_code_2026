# Pseudocode
#
# def get_sum_of_reachable_numbers()
#
#   reachable_numbers = {0}
#   make available_buttons list
#
#   repeat three times:
#       new_numbers = empty set
#       for number in reachable_numbers:
#           for button in available_buttons:
#               result = apply_button(number, button)
#               new_numbers.add(result)
#       reachable_numbers.update(new_numbers)
#
#   return sum(reachable_numbers)
#
#
# def apply_button(number, button):
#
#   match button:
#
#       case "[oct]":
#           convert number to octal somehow
#
#       case "[bksp]":
#           remove the rightmost digit from number
#           if number has only one digit:
#               replace number with 0
#
#       case _:
#           if button starts with "[*":
#               extract A from button
#               multiply number by A
#
#           if button starts with "[/":
#               extract A from button
#               divide number by A and round down
#
#           if button contains "->":
#               extract A and B from button
#               replace all occurrences of A in number with B
#
#           otherwise:
#               extract A from button
#               if number is 0:
#                   replace number with A
#               otherwise:
#                   append A to number
#
#   return number
