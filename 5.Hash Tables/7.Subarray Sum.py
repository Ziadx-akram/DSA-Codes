def subarray_sum(nums,target):
    check = {0:-1}
    currentSum = 0
    for i , num in enumerate(nums):
        currentSum += num
        if currentSum-target in check:
            start = check[currentSum-target] + 1
            end = i
            return [start,end]
        check[currentSum] = i
    return []




nums = [1, 2, 3, 4, 5]
target = 9
print ( subarray_sum(nums, target) )

nums = [-1, 2, 3, -4, 5]
target = 0
print ( subarray_sum(nums, target) )

nums = [2, 3, 4, 5, 6]
target = 3
print ( subarray_sum(nums, target) )

nums = []
target = 0
print ( subarray_sum(nums, target) )



"""
    EXPECTED OUTPUT:
    ----------------
    [1, 3]
    [0, 3]
    [1, 1]
    []

"""
