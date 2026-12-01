def product_of_three_most_common(numbers):
    counts = {}

    for num in numbers:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    sorted_numbers = sorted(counts, key=lambda num: counts[num], reverse=True)
    three_most_common = sorted_numbers[:3]

    product = 1

    for number in three_most_common:
        product *= number

    return product

def product_of_three_least_common(numbers):
    counts = {}

    for num in numbers:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    sorted_numbers = sorted(counts, key=lambda num: counts[num])
    three_least_common = sorted_numbers[:3]

    product = 1

    for number in three_least_common:
        product *= number

    return product

with open("day_1_input.md", "r") as file:
    numbers = [int(number) for number in file.read().split()]

print(product_of_three_most_common(numbers), product_of_three_least_common(numbers))
