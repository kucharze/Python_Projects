# Inserting is a O(1) operation in a linked list because we only need to change the pointers of the nodes.
# Nodes - 2 parts
# 1. Data
# 2. Pointer to the next node

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None # None means nothing, end of linked list