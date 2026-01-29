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
    def __r_contain(self,current_Node,value):
        if current_Node == None:
            return False
        if value == current_Node.value:
            return True
        if value < current_Node.value:
            return self.__r_contain(current_Node.left,value)
        if value > current_Node.value:
            return self.__r_contain(current_Node.right,value)
    def r_contain(self,value):
        return self.__r_contain(self.root , value)
    def __r_insert(self,current_Node,value):
        if current_Node == None:
            return Node(value)
        if value < current_Node.value:
            current_Node.left = self.__r_insert(current_Node.left,value)
        if value > current_Node.value:
            current_Node.right = self.__r_insert(current_Node.right,value)
        return current_Node
    def r_insert(self,value):
        if self.root == None:
            self.root = Node(value)
        self.__r_insert(self.root,value)
    def __r_delet(self,current_Node,value):
        if current_Node == None:
            return None
        if value < current_Node.value:
            current_Node.left = self.__r_delet(current_Node.left,value)
        elif value > current_Node.value:
            current_Node.left = self.__r_delet(current_Node.right,value)
        else:
            if current_Node.left == None and current_Node.right == None:
                return None
            elif current_Node.left == None:
                current_Node = current_Node.right
            elif current_Node.right == None:
                current_Node = current_Node.left
            else:
                sub_tree_min = self.min_value(current_Node.right)
                current_Node.value = sub_tree_min
                current_Node.right = self.__r_delet(current_Node.right,sub_tree_min)
        return current_Node
    def r_delet(self,value):
        self.__r_delet(self.root,value)
    def min_value(self,current_Node):
        while current_Node.left != None:
            current_Node = current_Node.left
        return current_Node.value

myTree = BST()
myTree.insert(2)
myTree.r_insert(1)
myTree.r_insert(3)

print("root:",myTree.root.value)
print("root.left:",myTree.root.left.value)
print("root.right:",myTree.root.right.value)

myTree.r_delet(2)
print("-----------------------")
print("root:",myTree.root.value)
print("root.left:",myTree.root.left.value)
print("root.right:",myTree.root.right)