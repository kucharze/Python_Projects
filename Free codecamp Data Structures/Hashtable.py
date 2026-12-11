#Most usefule in all of programing

#The key to a hashtable is a unique identifier for a value.

#Hash fucnction - takes a key and returns an index in the hashtable where the value is stored.
#simple hash function
def hash_function(key):
    return sum(ord(char) for char in key) % 8


#All operations in a hashtable are O(1) - constant time complexity
# Search, insert, delete

#Problem with collisions, when two different keys hash to the same index
