class Stack:
    def __init__(self):
        self.stack_list = []

    def print_stack(self):
        for i in range(len(self.stack_list)-1, -1, -1):
            print(self.stack_list[i])

    def is_empty(self):
        return len(self.stack_list) == 0

    def peek(self):
        if self.is_empty():
            return None
        else:
            return self.stack_list[-1]

    def size(self):
        return len(self.stack_list)

    def push(self, value):
        self.stack_list.append(value)

    def pop(self):
        if self.is_empty():
            return None
        else:
            return self.stack_list.pop()



def reverse_string(myString):
    myStack = Stack()
    listString = [*myString]
    for i in range(len(listString)):
        myStack.push(listString[i])
    for i in range(len(listString)):
        listString[i] = myStack.pop()
    return ''.join(listString)
# Other Method
def ReverseString(myString):
    stack = Stack()
    reversed_stack = ""
    for char in myString:
        stack.push(char)
    while not stack.is_empty():
        reversed_stack += stack.pop()
    return reversed_stack
    




my_string = 'hello'

print ( ReverseString(my_string) )



"""
    EXPECTED OUTPUT:
    ----------------
    olleh

"""
