# Write a program to find the maximum in the array ?

a = [10,15,5,-3,2,11,3]

max = a[0]

for i in range(len(a)):
    if max < a[i]:
        max = a[i]

print(max)
