#Leetcode 88


num1 = [1,2,3,0,0,0]
num2 = [2,5,6]


m = 3
n = 3
k = m +n-1
i = m-1
j = n-1

while i >= 0 and j >= 0:
    if num1[i] > num2[j]:
        num1[k] = num1[i]
        i -=1
        k-=1
    else:
        num1[k] = num2[j]
        j-=1
        k-=1

while j>=0:
    num1[k] = num2[j]
    k-=1
    j-=1

print(num1)