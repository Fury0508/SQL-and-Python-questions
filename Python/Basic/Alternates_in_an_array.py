#You are given an array arr[], the task is to return a list elements of arr in alternate order (starting from index 0).

# There are 2 ways to solve it phela direct slicing other 
# using for loop



arr = [1,2,3,4]

print(arr[::2])

l = []
for i in range(len(arr)):
    if i%2 ==0:
        l.append(arr[i])
    
print(l)
