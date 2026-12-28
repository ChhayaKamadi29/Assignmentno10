# Write a program to print list after removing even numbers.
numbers = [10, 15, 22, 33, 40, 55, 68, 71]
odd_numbers = []

for num in numbers:
    if num % 2 != 0:
        odd_numbers = odd_numbers + [num]

print("Original list:", numbers)
print("List after removing even numbers:", odd_numbers)