x = 121

reversNum = 0


while x > 0:
    digit = x %10
    reversNum = reversNum*10 + digit
    x //= 10
    
print(reversNum)
print(x)

