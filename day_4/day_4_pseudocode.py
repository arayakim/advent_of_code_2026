# Pseudocode
#
# def get_total_required_instructions(barcode_list):
#   running_total = 0
#   for barcode in barcode_list:
#       pattern_length = 1
#       pattern_valid = False
#       while pattern_valid is False:
#           create a pattern list with pattern_length positions
#           set all pattern positions to None
#           pattern_valid = True
#           compare each character in barcode with character at corresponding position
#           check only known characters, ignore positions containing "?"
#           if a pattern position has no known character
#               save the current character in that pattern position
#           else if the current character doesn't match the saved character
#               pattern_length is invalid
#               stop checking characters
#           if pattern_length is invalid
#               pattern_length += 1
#       running_total += first valid pattern length
#   return running_total
#
# open day_4_input.md
#   read contents into barcode_list, splitting by line
