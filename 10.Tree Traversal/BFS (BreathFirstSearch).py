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
    def BFS(self):
        current_node = self.root
        queue =  []
        result = []
        queue.append(current_node)
        while len(queue) > 0: #the queue is not empty
            current_node = queue.pop(0)
            result.append(current_node.value)
            if current_node.left != None:
                queue.append(current_node.left)
            if current_node.right != None:
                queue.append(current_node.right)
        return result
    def BFS_preOrder(self):
        result = []
        def traverse(current_node):
            result.append(current_node.value)
            if current_node.left != None:
                traverse(current_node.left)
            if current_node.right != None:
                traverse(current_node.right)
        traverse(self.root)
        return result
    def BFS_postOrder(self):
        results = []
        def traverse(current_node):
            if current_node.left != None:
                traverse(current_node.left)
            if current_node.right != None:
                traverse(current_node.right)
            results.append(current_node.value)
        traverse(self.root)
        return results
    def BFS_inOrder(self):
        results = []
        def traverse(current_node):
            if current_node.left != None:
                traverse(current_node.left)
            results.append(current_node.value)
            if current_node.right != None:
                traverse(current_node.right)
        traverse(self.root)
        return results
myTree = BST()
myTree.insert(41)
myTree.insert(21)
myTree.insert(76)
myTree.insert(18)
myTree.insert(27)
myTree.insert(52)
myTree.insert(82)
print(myTree.BFS())
print(myTree.BFS_preOrder())
print(myTree.BFS_postOrder())
print(myTree.BFS_inOrder())

#			41
#		   /  \
#         21   76					[41,21,76,18,27,52,82] by Breath First Search
#        /  \ /  \					[41,21,18,27,76,52,82] by Depth First Search Pre Order 
#       18 27 52 82					[18,27,21,52,82,76,41] by DFS Post Order
#       							[18,21,27,41,52,76,82] by DFS In Order