# Define a Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Preorder Traversal
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Inorder Traversal
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Postorder Traversal
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Height of the Binary Tree
def height(root):
    if root is None:
        return -1
    return 1 + max(height(root.left), height(root.right))


# Creating the Binary Tree
root = Node(23)
root.left = Node(5)
root.right = Node(18)

root.left.left = Node(70)
root.left.right = Node(10)
root.left.right.left = Node(8)

root.right.left = Node(15)
root.right.left.right = Node(12)


# Display Results
print("Preorder Traversal:")
preorder(root)

print("\nInorder Traversal:")
inorder(root)

print("\nPostorder Traversal:")
postorder(root)

print("\nHeight of the tree:", height(root))