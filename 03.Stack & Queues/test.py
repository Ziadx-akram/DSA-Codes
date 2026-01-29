def twoSum(nums, target):
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i
listme = [3,2,4]
target = 6
result = twoSum(listme,target)
print(result)