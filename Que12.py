#  Write a program to create three lists of numbers, their squares
# and cubes

n = int(input("Enter the number of elements: "))

numbers = []
squares = []
cubes = []

for i in range(1, n + 1):
    numbers = numbers + [i]
    squares = squares + [i * i]
    cubes = cubes + [i * i * i]

print("Numbers:", numbers)
print("Squares:", squares)
print("Cubes:", cubes)