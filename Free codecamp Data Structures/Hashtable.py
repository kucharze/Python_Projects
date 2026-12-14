#Most usefule in all of programing

#The key to a hashtable is a unique identifier for a value.

#Hash fucnction - takes a key and returns an index in the hashtable where the value is stored.
#simple hash function
def hash_function(key):
    return sum(ord(char) for char in key) % 8


#All operations in a hashtable are O(1) - constant time complexity
# Search, insert, delete

#Problem with collisions, when two different keys hash to the same index
# 2 solutions to collisions:
# 1. Chaining - store a list of values at each index in the hashtable
# 2. Open addressing - find the next available index in the hashtable

#Hashtable example

class HashTable:
    def __init__(self, size=8):
        self.size = size
        self.cells = [[] for _ in range(size)]
        
    def index(self, key):
        return sum(ord(c) for c in key) % self.size

    def put(self, key, value):
        cell = self.cells[self.index(key)]
        for pair in cell:
            if pair[0] == key:
                pair[1] = value
                return
        cell.append([key, value])


    def get(self, key):
        for k, v in self.cells[self.index(key)]:
            if k == key:
                return v

        return None

#Load factor - Num elements/Num cells
#When above 0.75, we double the size of the list
# - Resize the array
#Keys must be hashable

#Hash table problems
# 1. Counting
from collections import Counter
counts =  Counter("mississippi")
print(counts)#Dictionary of elements and how many times they are present
print(counts.most_common)#Prints out dict with top results

# 2. Duplicates
# If a set is smaller than a list, there are duplicates

# 3. Two sum
# fast way to solve it is to use a dictionary
def two_sums(nums,target):
    seen = {}
    for i,n in enumerate(nums):
        need = target
        if need in seen:
            return seen[need], i
        seen[n] = i

#4. Group Anagrams
groups = {}
for w in words:
    key = "".join(sorted(w))
    groups.setdefault(key, []).appened(w)

# 5. First Unique Letter
# Count with counter
#trades memory for speed

counts = Counter("swiss")

for i, ch in enumerate("swiss"):
    if counts[ch] == 1:
        print(ch,i)

#Three things to remember
#1 A hash function turns a key into an index: O(1)
#2 Collisions: Chaining, open addressing, resize
#3 In Python: dict and set first