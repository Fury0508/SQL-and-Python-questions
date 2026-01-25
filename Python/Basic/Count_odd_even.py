

arr = [1, 2, 3, 4, 5]
evenCount = 0
oddCount = 0
for i in range(len(arr)):
    if arr[i]%2 == 0:
        evenCount +=1
    else:
        oddCount +=1
print(oddCount,evenCount)