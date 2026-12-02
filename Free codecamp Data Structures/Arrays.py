# Arrays are a group of elements stored on next to the other in memory. They are used to store multiple values in a single variable. 
# In Python, arrays can be implemented using lists or the array module.
# Find the pattern of an address of an element in an array. 
# The address of the first element is given, and the size of each element is known. 
# The address of the nth element can be calculated using the formula:
# Address of nth element = Address of first element + (n - 1) * size
# (n - 1) is the index of an element

# Python lists are like arrays but store references to objects rather than the actual objects themselves.
# Every reference is a pointer to the actual object in memory.
# 8 bytes is one pointer element in a list.

a = [1, 2, 3, 4, 5]
a.append(6)  # Adds 6 to the end of the list

#Capacity of a list is the number of elements it can hold before it needs to resize.
# Reserved cells
# If the length of the list becomes greater than the capacity, 
# the list will resize itself to accommodate more elements.
