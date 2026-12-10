# Pseudocode
#
# from day_9_data import shapes, opposites, directions, print_times
#
# def get_total_print_time(grid):
#
#   height, width = len(grid), len(grid[0])
#
#   cells = [
#     (row, col)
#     for row in range(height)
#     for col in range(width)
#     if grid[row][col] != "#"
#   ]
#
#   cell_indexes = {cell: index for index, cell in enumerate(cells)}
#   shape_names = tuple(shapes)
#   shape_indexes = {shape: index for index, shape in enumerate(shape_names)}
#
#   create direction_masks for each direction
#     each mask represents which shapes connect in that direction
#
#   create compatible_shapes for each direction
#     each shape gets a mask of compatible neighboring shapes
#
#   create support_masks for each direction
#     precompute which shapes have at least one compatible shape in each possible neighbor domain
#
#   neighbors = [[] for _ in cells]
#   edges = []
#   allowed_shapes = []
#
#   for index, (row, col) in enumerate(cells):
#
#     available_directions = set()
#
#     for direction, (dr, dc) in directions.items():
#       neighbor = (row + dr, col + dc)
#
#       if neighbor not in cell_indexes:
#         continue
#
#       neighbor_index = cell_indexes[neighbor]
#       neighbors[index].append((direction, neighbor_index))
#       available_directions.add(direction)
#
#       if index < neighbor_index:
#         edges.append((index, direction, neighbor_index))
#
#     start with all shapes allowed
#     remove shapes that require connections outside the grid
#     add the remaining shapes to allowed_shapes
#
#   arcs = [
#     (cell, direction, neighbor)
#     for cell, cell_neighbors in enumerate(neighbors)
#     for direction, neighbor in cell_neighbors
#   ]
#
#   domains = []
#
#   for index, (row, col) in enumerate(cells):
#     tile = grid[row][col]
#
#     if tile == ".":
#       domain = allowed_shapes[index]
#     else:
#       domain = (1 << shape_indexes[tile]) & allowed_shapes[index]
#
#     domains.append(domain)
#
#   def eliminate_impossible_shapes(domains, changed_cell=None):
#
#     if changed_cell is None:
#       queue = arcs.copy()
#     else:
#       queue = [
#         (neighbor, opposites[direction], changed_cell)
#         for direction, neighbor in neighbors[changed_cell]
#       ]
#
#     use a queue to repeatedly remove shapes that have no compatible neighboring shape
#
#     if a cell has no possible shapes left:
#       return None
#
#     when a cell's domain changes, add its other neighboring arcs to the queue
#
#     create possible_parent and possible_size
#     create forced_parent and forced_size
#
#     def find(parent, cell):
#       find the root parent using path compression
#       return the root
#
#     def union(parent, size, first, second):
#       find both root parents
#
#       if they're already connected:
#         return False
#
#       join the smaller component to the larger component
#       update its size
#       return True
#
#     for cell, direction, neighbor in edges:
#
#       check whether the two cells can connect
#
#       if they can:
#         join their components in possible_parent
#
#       check whether the two cells must connect
#
#       if they must:
#         join their components in forced_parent
#
#         if they're already connected:
#           check whether the component contains every cell
#           if not:
#             return None
#
#     check whether all cells can belong to one connected component
#
#     if they can't:
#       return None
#
#     return domains
#
#   def search(domains, changed_cell=None):
#
#     domains = eliminate_impossible_shapes(domains, changed_cell)
#
#     if domains is None:
#       return None
#
#     unresolved = [
#       cell
#       for cell, domain in enumerate(domains)
#       if domain & (domain - 1)
#     ]
#
#     if not unresolved:
#       return domains
#
#     choose the unresolved cell with the fewest possible shapes
#
#     for shape in sorted(shape_names):
#       shape_bit = 1 << shape_indexes[shape]
#
#       if the shape isn't in the cell's domain:
#         continue
#
#       copy the domains and assign the chosen shape to the cell
#       recursively search using the updated domains
#
#       if a solution is found:
#         return the solution
#
#     return None
#
#   solution = search(domains)
#
#   if solution is None:
#     raise ValueError("No valid solution found")
#
#   total = 0
#
#   for index, (row, col) in enumerate(cells):
#     shape = shape_names[solution[index].bit_length() - 1]
#     position_factor = 1 + row + 1000 * col
#     total += print_times[shape] * position_factor
#
#   return total
#
# with open("day_9_input.md") as file:
#   grid = [
#     line.strip()
#     for line in file
#     if line.strip()
#     and set(line.strip()) <= set(".#|-F7LJ")
#   ]
#
# print(get_total_print_time(grid))
