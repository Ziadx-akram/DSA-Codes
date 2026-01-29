class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        
class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.length = 1

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1
        return True
    
    def print_list(self):
        values = []
        temp = self.head
        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next
        result = " -> ".join(values) if values else "Empty"
        print(result + " -> None")
        return result    
            
    def make_empty(self):
        self.head = None
        self.length = 0
    def SwapPairs(self):
        D = Node(0)
        D.next = first = self.head
        prev = D
        while first and first.next:
            second = first.next
            first.next = second.next
            second.next = prev.next
            prev.next = second
            prev = first
            first = prev.next
        self.head = D.next
        
            
ll = LinkedList(1)
ll.append(2)
ll.append(3)
ll.append(4)
ll.print_list()
print("=============")
ll.SwapPairs()
ll.print_list()
