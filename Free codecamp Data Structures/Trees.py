# A structure of nodes
# Root - The top most root
# Parent - The node above a given node
# Leaf - A node without children
# Siblings - Nodes that share a parent
# Subtree - A node and all the nodes below it
# Depth of a node - The number of steps from a root to this node

# Most popular type - Binary tree
# Every node has at most two children
# - Left Child, - Right Child

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

#Types of tree traversal
#preorder
#Postorder - Useful when we must persist children

# inorder
def inorder(node):
    if node is None:
        return

    inorder(node.left)
    print(node.value)
    inorder(node.right)

#level order
#goes in order from top to bottom