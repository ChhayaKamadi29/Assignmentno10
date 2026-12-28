###Write a program to create a new list from existing list which contains cube of each number of list.
numbers = [1, 2, 3, 4, 5]
cubes = []

for num in numbers:
    cube = num * num * num
    cubes = cubes + [cube]

print("Original list:", numbers)
print("List of cubes:", cubes)