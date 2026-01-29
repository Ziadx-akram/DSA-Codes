
### Inefficient way for Fibonacci Sequance
counter = 0
def fib(n):
    global counter
    counter +=1
    if n == 0 or n == 1:
        return n
    return fib(n-1) + fib(n-2)

n = 7
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")			#Number of Functions is 41
n = 20
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")			 #Number of Functions is 21932
n = 30
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")			#Number of Functions is 2714469
n = 35
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")			#Number of Functions is 32575172
print("#########################################")
## the Fibonacci Sequence Increase by 2^n

############################################################################################

### Efficient way using memoization ( Top down )
counter = 0
memo = [None] * 100 # list of None -> [None,None,None,......etc]
def fib(n):
    global counter
    counter += 1
    if memo[n] is not None:
        return memo[n]
    if n == 0 or n == 1:
        return n
    memo[n] = fib(n-1)+fib(n-2)
    return memo[n]
n = 7
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 13
n = 20
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 40
n = 30
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 61
n = 35
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 72
print("#########################################")    
    
### 41       --with Memoization--> 13
### 21932    --with Memoization--> 40
### 2714469  --with Memoization--> 61
### 32575172 --with Memoization--> 72
### It's more efficient

############################################################################################

### Efficient way using memoization ( bottom down )
counter = 0
def fib(n):
    fib_list = [0,1]
    global counter
    counter = 0
    for i in range(2,n+1):
        counter += 1
        next_fib = fib_list[i-1] + fib_list[i-2]
        fib_list.append(next_fib)
    return fib_list[n]

n = 7
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 13
n = 20
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 40
n = 30
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 61
n = 35
print(f"fib of {n} = {fib(n)}")
print(f"Counter: {counter}")				#Number of Functions is 72
print("#########################################")