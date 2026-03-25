'''# Trees: A tree is a data structure that consists of nodes connected by edges. Each node contains a value and may have zero or more child nodes. The topmost node is called the root, and nodes with no children are called leaves. Trees are used to represent hierarchical relationships and are commonly used in various applications such as file systems, databases, and algorithms.

# Binary Search Tree: A binary search tree (BST) is a type of binary tree where each node has at most two children, and the left child is less than the parent node, while the right child is greater than the parent node. This property allows for efficient searching, insertion, and deletion operations.
class node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def insert(root, value):
    if root is None:
        return node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def inorder(root):
    if root!=None:
        inorder(root.left)
        print(root.value,end=" ")
        inorder(root.right)
def preorder(root):
    if root!=None:
        print(root.value,end=" ")
        preorder(root.left)
        preorder(root.right)
def postorder(root):
    if root!=None:
        postorder(root.left)
        postorder(root.right)
        print(root.value,end=" ")

values = [15,10,18,7,12,17,20]
root = None
for x in values:
    root = insert(root, x)
print("Inorder Traversal: ")
inorder(root)
print()
print("Preorder Traversal: ")
preorder(root)
print()
print("Postorder Traversal: ")
postorder(root)
print()'''

# Write a program to count the number of nodes in binary search tree (in simple)
class node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def insert(root, value):
    if root is None:
        return node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def inorder(root):
    if root!=None:
        inorder(root.left)
        print(root.value,end=" ")
        inorder(root.right)
def preorder(root):
    if root!=None:
        print(root.value,end=" ")
        preorder(root.left)
        preorder(root.right)
def postorder(root):
    if root!=None:
        postorder(root.left)
        postorder(root.right)
        print(root.value,end=" ")
def countNodes(root):
    if root is None:
        return 0
    return countNodes(root.left) + countNodes(root.right)
values = [15,10,18,7,12,17,20]
root = None
for x in values:
    root = insert(root, x)
print("Inorder Traversal: ")
inorder(root)
print()
print("Preorder Traversal: ")
preorder(root)
print()
print("Postorder Traversal: ")
postorder(root)
print()
print("Number of nodes in the binary search tree:", countNodes(root))

# Write a program to count leaf nodes in binary search tree
def countLeafNodes(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return countLeafNodes(root.left) + countLeafNodes(root.right)
print("Number of leaf nodes in the binary search tree:", countLeafNodes(root))

# Write a program to find sum of nodes in binary search tree
def sum(root):
    if root is None:
        return 0
    return sum(root.left) + sum(root.right) + root.value
print("Sum of nodes in the binary search tree:", sum(root))

# Write a program to find height of binary search tree
def height(root):
    if root is None:
        return -1
    return max(height(root.left), height(root.right)) + 1
print("Height of the binary search tree:", height(root))


# Write a program to implement level order traversing in Binary search tree
def BTS(root):
    queue = dequeue([root])
    while queue:
        Node = queue.popleft()
        if Node is None:
            return 
        print("Node.data,end=" )
        queue.append(Node.left)
        queue.append(Node.right)
BTS(root)


# Write a program to find minimum and maximum value in binary search tree
def findMin(root):
    if root is None:
        return None
    while root.left is not None:
        root = root.left
    return root.value
def findMax(root):
    if root is None:
        return None
    while root.right is not None:
        root = root.right
    return root.value
print("Minimum value in the binary search tree:", findMin(root))
print("Maximum value in the binary search tree:", findMax(root))