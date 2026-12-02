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
# Most append times are O(1) but occasionally it will be O(n) when the list needs to resize.

# Inserting at the beginning of the list
a.insert(0, 0)  # Inserts 0 at the beginning of the list
#O(n) time complexity because all the elements need to be shifted to the right.

#removing an element from the list
a.remove(3)  # Removes the first occurrence of 3 from the list
a.pop()  # Removes and returns the last element of the list

a.pop(0)  # Removes and returns the first element of the list
#Elements after the removed element are shifted to the left, so it has O(n) time complexity.

#Using in keyword to check if an element is in the list
if 4 in a:
    print("4 is in the list")
    
def find(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return True
    return False

# Worst case time complexity of the above function is O(n) because in the worst case, 
# we may have to check all the elements in the list to find the target.


#Slicing
b = a[1:4]  # Returns a new list containing elements from index 1 to 3 (4 is not included)
c = a[:3]   # Returns a new list containing elements from index 0 to 2 (3 is not included)
d = a[1:]   # Returns a new list containing elements from index 1 to the end of the list

#time complexity of slicing is O(k) where k is the number of elements in the slice.

#Assignment is not a copy
d = a  # d is now a reference to the same list as a

grid = [[0] * 3] * 3  # Creates a 3x3 grid with all elements initialized to 0
# A trap because all the rows are references to the same list, 
# so changing one element will change all the rows.

#The correct way to create a 2D list is to use a list comprehension:
grid = [[0] * 3 for _ in range(3)]  
# Creates a 3x3 grid with all elements initialized to 0, and each row is a separate list.
