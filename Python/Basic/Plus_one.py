# Leetcode quesiton Plus one .



def plus_one(nums):
    n = len(nums)


    for i in range(len(nums)-1,-1,-1):
        if nums[i] < 9:
            nums[i] +=1
            return nums
        else:
            nums[i] = 0

    nums.insert(0,1)
    return nums

nums = [9,9,9]
op = plus_one(nums)
print(op)
