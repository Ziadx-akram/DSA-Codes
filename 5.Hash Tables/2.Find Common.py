list1 = [1,2,5]
list2 = [3,4,6]

def itemCommon(list1,list2):
    for i in list1:
        for j in list2:
            if i == j :
                return True
    return False

print(itemCommon(list1,list2))

def itemCommonEff(list1,list2):
    check = {}
    for i in list1:
        check[i] = True
    for j in list2:
        if j in check:
            return True
    return False

print(itemCommonEff(list1,list2))