##Write a program to remove duplicates from the list.

numbers = [10, 20, 10, 30, 40, 20, 50, 30]
unique_numbers = []

for item in numbers:
    is_duplicate = False
    for existing in unique_numbers:
        if item == existing:
            is_duplicate = True
            break
    if not is_duplicate:
        unique_numbers = unique_numbers + [item]

print("Original list:", numbers)
print("List without duplicates:", unique_numbers)