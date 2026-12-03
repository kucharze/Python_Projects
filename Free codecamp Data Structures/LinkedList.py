# Inserting is a O(1) operation in a linked list because we only need to change the pointers of the nodes.
# Nodes - 2 parts
# 1. Data
# 2. Pointer to the next node

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None # None means nothing, end of linked list

#head is the first node of the linked list
        
a = Node(10) # Create a node with data 1
b = Node(20) # Create a node with data 2
c = Node(30) # Create a node with data 3

a.next = b # a points to b
b.next = c # b points to c
Head = a # Head points to a

# Reading a linked list is a O(n) operation because 
# we need to traverse the list to find the node we want to read.
# Don't know address of the next node, so we need to traverse the list to find it.

#Insert, Remove, Doubly linked list

#Insertion
#Do not need to move any notes
n = Node(15) # Create a node with data 15
n.next = b # n points to b
a.next = n # a points to n

#delete a node
a.next = n.next # a points to b, n is removed from the list
#Python will clean the memory of the node n because there are no references to it.

#Finding a node
#We need to traverse the list to find the node we want to find.
# O(n) time complexity because we may have to traverse the entire list to find the node we want.

#inserting at end of the linked list
# Will take O(N) time complexity because we need to traverse the entire list to find the last node.
# Can be fixed if we keep a tail reference to the last node of the linked list.

#Doubly linked list
# Each node has a pointer to the next node and the previous node.
# This allows for bidirectional traversal of the list.