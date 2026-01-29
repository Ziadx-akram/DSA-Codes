
# Immutable Objects

x = 2
y = x
print("======================================")
print(f"x address is {id(x)} and y address is {id(y)}")
print("This is x and y have same address is",id(x))
print("======================================")
y = 10 
print("======================================")
print(f"x address is {id(x)} and y address is {id(y)}")
print("The value 2 doesn't change for x and y instend the y point to value 10 in another address")
print("======================================")

# Mutable Objects 

dict1 = {"value" : 1}
dict2 = dict1

print("======================================")
print(f"dict1 address is {id(dict1)} and dict1 address is {id(dict2)}")
print(f"dict1 value {dict1} and dict2 value {dict2}")
print("This is dict1 and dict2 have same address is",id(dict1))
print("======================================")

dict2["value"] = 2
print("======================================")
print(f"dict1 value = {dict1} and dict1 value = {dict2}")
print(f"dict2 address is {id(dict1)} and dict2 address is {id(dict2)}")
print("The value of dict1 and dict2 change to 2 and they have same address")
print("======================================")