# Inserting is a O(1) operation in a linked list because we only need to change the pointers of the nodes.
# Nodes - 2 parts
# 1. Data
# 2. Pointer to the next node

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None # None means nothing, end of linked list

#head is the first node of the linked list
        
a = Node(1) # Create a node with data 1
b = Node(2) # Create a node with data 2
c = Node(3) # Create a node with data 3

# Reading a linked list is a O(n) operation because 
# we need to traverse the list to find the node we want to read.
# Don't know address of the next node, so we need to traverse the list to find it.

#Insert, Remove, Doubly linked list

#Insertion
#Do not need to move any notes