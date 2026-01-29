def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)


print(factorial(5))



nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
def remove_element(nums, val):
    # 'i' acts as the write pointer for valid values
    i = 0
    
    # Scan every number in the list
    for x in nums:
        # If the number is NOT the one we want to remove, keep it
        if x != val:
            nums[i] = x
            i += 1
            
    # CRITICAL STEP FOR PYTHON LISTS:
    # Delete the leftover elements from index 'i' to the end.
    # This physically shortens the list so it matches the test expectation.
    del nums[i:]
            
    # Return the new length
    return i
            

print(remove_element(nums1,1))