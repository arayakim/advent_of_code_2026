def get_sum_of_reachable_numbers(max_presses=None):

    reachable_numbers = {0}

    with open("day_5_input.md") as file:
        available_buttons = file.read().split()

    presses = 0

    while max_presses is None or presses < max_presses:
        new_numbers = set()

        for number in reachable_numbers:
            for button in available_buttons:
                result = apply_button(number, button)

                if max_presses is None and result > 9999:
                    result = number

                if result not in reachable_numbers:
                    new_numbers.add(result)

        if not new_numbers:
            break

        reachable_numbers.update(new_numbers)
        presses += 1

    return sum(reachable_numbers)

def apply_button(number, button):

    match button:
        case "[oct]":
            number = int(oct(number)[2:])

        case "[bksp]":
            number //= 10

        case _:
            if button.startswith("[*"):
                number *= int(button[2:-1])

            elif button.startswith("[/"):
                number //= int(button[2:-1])

            elif "->" in button:
                A, B = button[1:-1].split("->")
                number = int(str(number).replace(A, B))

            else:
                digit = int(button[1:-1])
                number = number * 10 + digit if number else digit

    return number

print(get_sum_of_reachable_numbers(3), get_sum_of_reachable_numbers())
