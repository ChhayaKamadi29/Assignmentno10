#Write a program to reverse the list.

lst = [10, 20, 30, 40, 50]
rev = []

for i in range(len(lst) - 1, -1, -1):
    rev.append(lst[i])

print("Original list =", lst)
print("Reversed list =", rev)