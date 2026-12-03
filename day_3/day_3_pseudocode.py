# Part 1 Pseudocode
#
# define a function that takes grid
#   square_count = 0
#   loop through each row
#       loop through each position in each row
#           square_size = 1
#           while square remains within grid boundaries
#               if grid[row][index] is a hashtag, and there is also a hashtag at:
#                   grid[row][index + square_size]
#                   grid[row + square_size][index]
#                   grid[row + square_size][index + square_size]
#                   square_count += 1
#               increase square_size by 1
#   return square_count
#
#
# Part 2 Pseudocode
#
# define a function that takes grid
#   square_count = 0
#   create an empty set to store squares already counted
#   collect the coordinates of every hashtag in the grid
#
#   loop through every pair of hashtag coordinates
#       calculate the horizontal and vertical distance between them
#
#       rotate the distance 90 degrees clockwise
#           calculate the coordinates of the other two corners
#           check whether both corners contain hashtags
#           if they do:
#               collect the coordinates of all four corners
#               check if the square is already in the set
#               if it isn't:
#                   add the square to the set
#                   square_count += 1
#
#       rotate the distance 90 degrees counterclockwise
#           calculate the coordinates of the other two corners
#           check whether both corners contain hashtags
#           if they do:
#               collect the coordinates of all four corners
#               check if the square is already in the set
#               if it isn't:
#                   add the square to the set
#                   square_count += 1
#
#   return square_count
#
#
# open day_3_input.md
#   read contents into grid, splitting by lines
