from fractions import Fraction


def build_equations(location_lines):
    equations = []
    locations = set()

    for line in location_lines:
        location, instruction = line.split(" is ", 1)
        locations.add(location)

        if instruction.startswith("at "):
            x, y = map(int, instruction.removeprefix("at ").split(","))

            equations.append(({location: 1}, (x, y)))

        elif " from " in instruction:
            offset, reference = instruction.split(" from ")
            dx, dy = map(int, offset.split(","))

            locations.add(reference)

            equations.append((
                {location: 1, reference: -1},
                (dx, dy)
            ))

        elif instruction.startswith("between "):
            first, second = instruction.removeprefix("between ").split(" and ")

            locations.update((first, second))

            equations.append((
                {location: 2, first: -1, second: -1},
                (0, 0)
            ))

    return equations, locations


def solve_equations(equations, locations, target):
    names = sorted(locations)
    indexes = {name: i for i, name in enumerate(names)}
    target_index = indexes[target]

    rows = []

    for coefficients, (x, y) in equations:
        row = {}

        for name, value in coefficients.items():
            index = indexes[name]
            row[index] = row.get(index, 0) + value

        row = {index: Fraction(value) for index, value in row.items() if value}
        rows.append([row, Fraction(x), Fraction(y)])

    pivot_columns = [] # for the variables I find pivots for
    pivot_row = 0 # current index in rows

    for column in range(len(names)):
        selected = next(
            (index for index in range(pivot_row, len(rows))
             if rows[index][0].get(column, 0)),
            None
        )

        if selected is None:
            continue

        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]

        coefficients, x, y = rows[pivot_row]
        pivot = coefficients[column]

        # divide the coefficients by pivot
        coefficients = {
            index: value / pivot
            for index, value in coefficients.items()
        }

        # divide the coordinates by pivot, rows[pivot_row] is now the pivot equation
        rows[pivot_row] = [coefficients, x / pivot, y / pivot]

        # eliminate variable from every other row.
        for r in range(len(rows)):
            if r == pivot_row:
                continue

            factor = rows[r][0].get(column, 0)

            if factor == 0:
                continue

            for index, value in coefficients.items():
                new_value = rows[r][0].get(index, 0) - factor * value

                if new_value == 0:
                    rows[r][0].pop(index, None)
                else:
                    rows[r][0][index] = new_value

            rows[r][1] -= factor * rows[pivot_row][1] # same subtraction on x
            rows[r][2] -= factor * rows[pivot_row][2] # same subtraction on y

        pivot_columns.append(column)
        pivot_row += 1

        if pivot_row == len(rows):
            break

    target_row = pivot_columns.index(target_index)
    coefficients, x, y = rows[target_row]

    return int(x), int(y)


def solve(location_lines):
    equations, locations = build_equations(location_lines)
    return solve_equations(equations, locations, "X") # or "SHOVEL" for Part 1


with open("day_7_input.md") as file:
    location_lines = file.read().splitlines()

x, y = solve(location_lines)
print(f"X: {x},{y}")
