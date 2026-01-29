class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Stack:
    def __init__(self,value):
        newNode = Node(value)
        self.top = newNode
        self.length = 1
        
    def print_stack(self):
        temp = self.top
        while temp:
            print(temp.value)
            temp = temp.next
    def push(self,value):
        newNode = Node(value)
        if self.top:
            newNode.next = self.top
            self.top = newNode
        else:
            self.top = newNode
        self.length += 1 
            
### Other Way
#     def push(self, value):
#         new_node = Node(value)
#         if self.height == 0:
#             self.top = new_node
#         else:
#             new_node.next = self.top
#             self.top = new_node
#         self.height += 1
    def pop(self):
        if self.length == 0:
            return None
        temp = self.top
        self.top = self.top.next
        temp.next = None
        self.length -= 1
        return temp
            


myStack = Stack(1)
myStack.push(2)
myStack.push(3)
myStack.push(4)
myStack.print_stack()
print("=========================")
print(myStack.pop().value)
print(myStack.pop().value)
print(myStack.pop().value)
print(myStack.pop().value)
print(myStack.pop())
myStack.push(7)
myStack.push(8)
myStack.print_stack()

