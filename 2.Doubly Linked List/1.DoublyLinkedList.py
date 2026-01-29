class Node:
    def __init__(self,value):
        self.value = value
        self.next  = None
        self.prev  = None

class DoublyLinkedList:
    def __init__(self,value):
        newNode = Node(value)
        self.head = newNode
        self.tail = newNode
        self.length = 1
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
    def append(self,value):
        newNode = Node(value)
        if self.length:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail = newNode
        else:
            self.head = newNode
            self.tail = newNode
        self.length +=1
        return True
    def pop(self):
        temp = self.tail
        if self.length == 0:
            return None
        elif self.length == 1:
            self.head = None
            self.tail = None
        else:
            temp = self.tail
            self.tail = self.tail.prev
            self.tail.next = None
            temp.prev = None
        self.length -= 1
        return temp
    def prepend(self,value):
        newNode = Node(value)
        if self.length == 0:
            self.head = newNode
            self.tail = newNode
        else:
            self.head.prev = newNode
            newNode.next = self.head
            self.head = newNode
        self.length += 1
        return True
    def pop_first(self):
        temp = self.head
        if self.length == 0:
            return None
        elif self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.head = temp.next
            self.head.prev = None
        self.length -= 1
        return temp
    def get(self,index):
        #this is the optimam method to find element form start and form end
        # if the index in the first half the effecient way to start form the head
        # if the index in the second half the effecient way to start form the tail
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        if index < self.length/2: #the element in the first half
            for _ in range(index):
                temp = temp.next
        else:                     #the element in the second half
            temp = self.tail
            for _ in range(self.length-1 , index , -1):
                temp = temp.prev
        return temp
    def set_value(self,index,value):
        temp = self.get(index)
        if temp:
            temp.value = value
            return True
        return False
    def insert(self, index, value):
        if index < 0 or index > self.length:
            return False
        if index == 0:
            return self.prepend(value)
        if index == self.length:
            return self.append(value)

        new_node = Node(value)
        before = self.get(index - 1)
        after = before.next

        new_node.prev = before
        new_node.next = after
        before.next = new_node
        after.prev = new_node
        
        self.length += 1   
        return True 
    def remove(self, index):
        if index < 0 or index >= self.length:
            return None
        if index == 0:
            return self.pop_first()
        if index == self.length - 1:
            return self.pop()
        temp = self.get(index)
        temp.next.prev = temp.prev
        temp.prev.next = temp.next
        temp.next = None
        temp.prev = None
        self.length -= 1
        return temp
          
        
        
                
            
            
            

            
Dll = DoublyLinkedList(1)
Dll.append(2)
Dll.append(3)
Dll.append(4)
Dll.set_value(1,3)
Dll.insert(0,0)
Dll.insert(2,2)
Dll.insert(6,5)
#Dll.insert(1,2)
Dll.print_list()
print(f"the length of Dll is {Dll.length}")
print("*******************")
Dll.remove(0)
Dll.remove(2)
Dll.remove(4)
Dll.print_list()
print(f"the length of Dll is {Dll.length}")
