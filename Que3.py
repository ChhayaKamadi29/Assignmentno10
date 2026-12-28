#Write a program to find the second largest element in the list.

lst = [10, 25, 5, 40, 15]

largest = lst[0]
second = None

for i in lst:
    if i > largest:
        second = largest
        largest = i
    elif i != largest and (second is None or i > second):
        second = i

print("Second largest element =", second)