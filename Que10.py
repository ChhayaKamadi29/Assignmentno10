# Write a program to remove all occurrences of a given element in the list.
numbers = [10, 20, 30, 20, 40, 20, 50]
target = int(input("Enter the element to remove: "))

new_list = []

for item in numbers:
    if item != target:
        new_list = new_list + [item]

print("Original list:", numbers)
print("List after removing all occurrences of", target, ":", new_list)