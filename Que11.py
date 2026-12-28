# Write a program to print all numbers which are divisible by m and n in the list.
numbers = [10, 15, 20, 30, 45, 50, 60, 75]
m = int(input("Enter the value of m: "))
n = int(input("Enter the value of n: "))

print(f"Numbers divisible by both {m} and {n}:")
found = False

for num in numbers:
    if num % m == 0 and num % n == 0:
        print(num)
        found = True

if not found:
    print("No numbers found.")