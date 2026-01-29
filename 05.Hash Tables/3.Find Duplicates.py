def find_duplicates(theList):
    check = {}
    duplicateList = []
    for i in theList:
        if i in check:
            check[i] += 1
        else:
            check[i] = 1
    for i in check:
        if check[i] > 1:
            duplicateList.append(i)
    return duplicateList

# Other Method
def findDuplicates(nums):
    num_counts = {}
    for num in nums:
        # in get method the second parameter for default value if there is the desired key in the
        # dict , by default it return None but we pass 0 so it return 0
        # we increment it by 1 to start from 1
        num_counts[num] = num_counts.get(num, 0) + 1 
    duplicates = []
    # num for the key and count for the value 
    for num, count in num_counts.items():
        if count > 1:
            duplicates.append(num)
    return duplicates




print ( find_duplicates([1, 2, 3, 4, 5]) )
print ( find_duplicates([1, 1, 2, 2, 3]) )
print ( find_duplicates([1, 1, 1, 1, 1]) )
print ( find_duplicates([1, 2, 3, 3, 3, 4, 4, 5]) )
print ( find_duplicates([1, 1, 2, 2, 2, 3, 3, 3, 3]) )
print ( find_duplicates([1, 1, 1, 2, 2, 2, 3, 3, 3, 3]) )
print ( find_duplicates([]) )



"""
    EXPECTED OUTPUT:
    ----------------
    []
    [1, 2]
    [1]
    [3, 4]
    [1, 2, 3]
    [1, 2, 3]
    []

"""

