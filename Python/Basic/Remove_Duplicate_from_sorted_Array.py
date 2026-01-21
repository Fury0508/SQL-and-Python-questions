# Write a program to remove duplicate from the sorted array . 
# as the array is sorted so if repeated it will next one 


nums = [11,11,44,44,55]
k = 1

temp = [0] *len(nums)

temp[0] = nums[0]
for i in range(1,len(nums)):
    if nums[i] == nums[i-1]:
        continue
    else:
        temp[k] = nums[i]
        k+=1

for i in range(0,k):
    nums[i] = temp[i]

print(nums[:k])
print(k)