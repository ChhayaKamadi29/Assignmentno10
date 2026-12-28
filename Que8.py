# Write a program to create a duplicate of an existing list. It should not point to same list.
original_list = [10, 20, 30, 40, 50]
duplicate_list = []

for item in original_list:
    duplicate_list = duplicate_list + [item]

# Modify the duplicate list to prove it doesn't point to the same list
duplicate_list[0] = 99

print("Original list:", original_list)
print("Duplicate list:", duplicate_list)