#Accept a number from user and check if this element is present in the list or not. Also tell how many times it is present in the list.

li = [10, 20, 30, 20, 40, 20, 50]

n = int(input("Enter a number: "))
count = 0

for i in li:
    if i == n:
        count = count + 1

if count > 0:
    print("Element is present in the list")
    print("Number of times present =", count)
else:
    print("Element is not present in the list")