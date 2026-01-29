class Node:
    def __init__(self,value):
        self.value = value
        self.right = None
        self.left  = None

class BST:
    def __init__(self):
        self.root = None
    def insert(self,value):
        newNode = Node(value)
        if self.root is None:
            self.root = newNode
            return True
        temp = self.root
        while True:
            if newNode.value == temp.value:
                return False
            if newNode.value < temp.value:
                if temp.left is None:
                    temp.left = newNode
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = newNode
                    return True
                temp = temp.right
    def contain(self,value):
        temp = self.root
        while temp:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False   
            

myTree = BST()
myTree.insert(4)
myTree.insert(3)
myTree.insert(5)

print(myTree.root.value)
print(myTree.root.left.value)
print(myTree.root.right.value)
print(myTree.contain(3))