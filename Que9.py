##Write a program of having n number of elements in the list and find out even and odd elements in that list and then create two separate lists which will have even elements and other will have odd elements.
n = int(input("Enter the number of elements: "))
numbers = []

# Accept n elements from the user
for i in range(n):
    element = int(input(f"Enter element {i + 1}: "))
    numbers = numbers + [element]

even_list = []
odd_list = []

# Separate even and odd elements
for num in numbers:
    if num % 2 == 0:
        even_list = even_list + [num]
    else:
        odd_list = odd_list + [num]

print("Original list:", numbers)
print("Even elements list:", even_list)
print("Odd elements list:", odd_list)