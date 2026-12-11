#First one in is the first one out (FIFO)

#Three main operations
# 1. Enqueue - add an item to the end of the queue
# 2. Dequeue - remove an item from the front of the queue
# 3. Peek - view the item at the front of the queue without removing it

import queue

queue = queue.Queue()

from collections import deque
#Deque is a double-ended queue that allows you to 
#add and remove items from both ends of the queue.
# It is implemented as a doubly linked list, which 
# makes it more efficient than a regular list for 
# adding and removing items from the front of the queue.

#Deque is faster than a list for adding and removig items
#The list does not require shiftig elements around when adding them