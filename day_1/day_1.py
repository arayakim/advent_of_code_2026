def product_of_three_by_commonness(numbers, reverse=False):
    counts = {}

    for num in numbers:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    sorted_numbers = sorted(counts, key=lambda num: counts[num], reverse=reverse)

    product = 1

    for number in sorted_numbers[:3]:
        product *= number

    return product


with open("day_1_input.md", "r") as file: #prefix 'new_' on day_2_input.md for the rearranged input
    numbers = [int(number) for number in file.read().split()]

print(product_of_three_by_commonness(numbers, reverse=True), product_of_three_by_commonness(numbers))
