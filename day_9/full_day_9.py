
from day_9_data import shapes, opposites, directions, print_times


def get_total_print_time(grid):
    height, width = len(grid), len(grid[0])

    cells = [
        (row, col)
        for row in range(height)
        for col in range(width)
        if grid[row][col] != "#"
    ]

    cell_indexes = {cell: index for index, cell in enumerate(cells)}
    shape_names = tuple(shapes)
    shape_indexes = {shape: index for index, shape in enumerate(shape_names)}

    direction_masks = {
        direction: sum(
            1 << index
            for index, shape in enumerate(shape_names)
            if direction in shapes[shape]
        )
        for direction in directions
    }

    compatible_shapes = {
        direction: [
            sum(
                1 << index
                for index, neighbor_shape in enumerate(shape_names)
                if (opposites[direction] in shapes[neighbor_shape])
                == (direction in shapes[shape])
            )
            for shape in shape_names
        ]
        for direction in directions
    }

    support_masks = {
        direction: [
            sum(
                1 << index
                for index in range(len(shape_names))
                if compatible_shapes[direction][index] & neighbor_mask
            )
            for neighbor_mask in range(1 << len(shape_names))
        ]
        for direction in directions
    }

    neighbors = [[] for _ in cells]
    edges = []
    allowed_shapes = []

    for index, (row, col) in enumerate(cells):
        available_directions = set()

        for direction, (dr, dc) in directions.items():
            neighbor = (row + dr, col + dc)

            if neighbor not in cell_indexes:
                continue

            neighbor_index = cell_indexes[neighbor]
            neighbors[index].append((direction, neighbor_index))
            available_directions.add(direction)

            if index < neighbor_index:
                edges.append((index, direction, neighbor_index))

        allowed = (1 << len(shape_names)) - 1

        for direction in directions:
            if direction not in available_directions:
                allowed &= ~direction_masks[direction]

        allowed_shapes.append(allowed)

    arcs = [
        (cell, direction, neighbor)
        for cell, cell_neighbors in enumerate(neighbors)
        for direction, neighbor in cell_neighbors
    ]

    domains = []

    for index, (row, col) in enumerate(cells):
        tile = grid[row][col]

        if tile == ".":
            domain = allowed_shapes[index]
        else:
            domain = (1 << shape_indexes[tile]) & allowed_shapes[index]

        domains.append(domain)

    def eliminate_impossible_shapes(domains, changed_cell=None):
        if changed_cell is None:
            queue = arcs.copy()
        else:
            queue = [
                (neighbor, opposites[direction], changed_cell)
                for direction, neighbor in neighbors[changed_cell]
            ]

        queued = set(queue)
        position = 0

        while position < len(queue):
            cell, direction, neighbor = queue[position]
            position += 1
            queued.discard((cell, direction, neighbor))

            current = domains[cell]
            neighbor_domain = domains[neighbor]
            updated = current & support_masks[direction][neighbor_domain]

            if updated == current:
                continue

            if not updated:
                return None

            domains[cell] = updated

            for neighbor_direction, other in neighbors[cell]:
                if other == neighbor:
                    continue

                arc = (other, opposites[neighbor_direction], cell)

                if arc not in queued:
                    queue.append(arc)
                    queued.add(arc)

        possible_parent = list(range(len(cells)))
        possible_size = [1] * len(cells)

        forced_parent = list(range(len(cells)))
        forced_size = [1] * len(cells)

        def find(parent, cell):
            while parent[cell] != cell:
                parent[cell] = parent[parent[cell]]
                cell = parent[cell]
            return cell

        def union(parent, size, first, second):
            first_root = find(parent, first)
            second_root = find(parent, second)

            if first_root == second_root:
                return False

            if size[first_root] < size[second_root]:
                first_root, second_root = second_root, first_root

            parent[second_root] = first_root
            size[first_root] += size[second_root]

            return True

        for cell, direction, neighbor in edges:
            cell_domain = domains[cell]
            neighbor_domain = domains[neighbor]

            cell_mask = direction_masks[direction]
            neighbor_mask = direction_masks[opposites[direction]]

            can_connect = (
                cell_domain & cell_mask
                and neighbor_domain & neighbor_mask
            )

            if can_connect:
                union(
                    possible_parent,
                    possible_size,
                    cell,
                    neighbor
                )

            must_connect = (
                not (cell_domain & ~cell_mask)
                and not (neighbor_domain & ~neighbor_mask)
            )

            if must_connect:
                connected = union(
                    forced_parent,
                    forced_size,
                    cell,
                    neighbor
                )

                if not connected:
                    root = find(forced_parent, cell)

                    if forced_size[root] < len(cells):
                        return None

        possible_root = find(possible_parent, 0)

        if possible_size[possible_root] != len(cells):
            return None

        return domains

    def search(domains, changed_cell=None):
        domains = eliminate_impossible_shapes(domains, changed_cell)

        if domains is None:
            return None

        unresolved = [
            cell
            for cell, domain in enumerate(domains)
            if domain & (domain - 1)
        ]

        if not unresolved:
            return domains

        cell = min(unresolved, key=lambda cell: domains[cell].bit_count())

        for shape in sorted(shape_names):
            shape_bit = 1 << shape_indexes[shape]

            if not domains[cell] & shape_bit:
                continue

            updated = domains.copy()
            updated[cell] = shape_bit

            result = search(updated, cell)

            if result is not None:
                return result

        return None

    solution = search(domains)

    if solution is None:
        raise ValueError("No valid solution found")

    total = 0

    for index, (row, col) in enumerate(cells):
        shape = shape_names[solution[index].bit_length() - 1]
        position_factor = 1 + row + 1000 * col
        total += print_times[shape] * position_factor

    return total


with open("day_9_input.md") as file:
    grid = [
        line.strip()
        for line in file
        if line.strip()
        and set(line.strip()) <= set(".#|-F7LJ")
    ]

print(get_total_print_time(grid))
