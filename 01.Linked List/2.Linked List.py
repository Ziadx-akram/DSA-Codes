class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        
class LinkedList:
    def __init__(self,value):
        new_Node = Node(value)
        self.head = new_Node
        self.tail = new_Node
        self.length = 1
        
    def printList(self):
        temp = self.head
        while (temp) is not None:
            print(temp.value)
            temp = temp.next
    def append(self,value):
        new_Node = Node(value)
        if self.head is None:
            self.head = new_Node
            self.tail = new_Node
            self.length = 1
        else:
            self.tail.next = new_Node
            self.tail = new_Node
            self.length += 1
            return True
    def pop(self):
        if self.length == 0:
            return None
        temp = pre = self.head
        while(temp.next):
            pre = temp
            temp = temp.next
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp
    def prepend(self,value):
        NewNode = Node(value)
        if (self.head): 
            NewNode.next = self.head
            self.head = NewNode
        else:
            self.head 	= NewNode
            self.tail 	= NewNode
        self.length += 1
        return True
    def popFirst(self):
        temp = self.head  # Store the first item in temp var
        if self.head :	  # Check there is a item in the head
            self.head = self.head.next # make the head point to the next item
            temp.next = None # the next attribute for the privous head be None
            self.length -=1	 # decrement the length of the Linked List
            if self.length == 0:
                self.tail = None
        else:
            return None# if the Linked List is empty return None to avoid error of None.value
        return temp    # return the value of the poped item
    def get(self,index):
        temp = self.head
        if (index < 0 or index >= self.length):
            return None
        for _ in range(index):
            temp = temp.next
        return temp
    def set(self,index,value):
        temp = self.get(index)
        if temp:
            temp.value = value
            return True
        return False
    def insert(self,index,value):
        if (index < 0 or index > self.length):
            return None
        if index == 0:
            return self.prepend(value)
        if index == self.length:
            return self.append(value)
        NewNode = Node(value)
        temp = self.get(index-1)
        NewNode.next = temp.next
        temp.next = NewNode
        self.length +=1
        return True
    def remove(self,index):
        if (index < 0 or index >= self.length):
            return False
        if index == 0:
            return self.popFirst()
        if index == self.length:
            return self.pop()
        prev = self.get(index-1)
        removedItem = prev.next
        prev.next = removedItem.next
        removedItem.next = None
        self.length -= 1
        return removedItem
    def reverse(self):
        temp = self.head
        Before = None
        self.head = self.tail
        self.tail = temp
        for _ in range(self.length):
            After = temp.next
            temp.next = Before
            Before = temp
            temp = After
            
        
   
        
         
             
            
        
            
            
        
        
myLinkedList = LinkedList(1)
myLinkedList.append(2)
myLinkedList.append(3)
myLinkedList.append(4)



print("******************")

print(myLinkedList.length)


print("*******************")
myLinkedList.printList()
myLinkedList.reverse()
myLinkedList.reverse()

print("*******************")
myLinkedList.printList()








