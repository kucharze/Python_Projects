#Last In, First Out (LIFO) data structure
#Three operations:
#1. Push - Add an element to the top of the stack
#2. Pop - Remove the top element from the stack
#3. Peek - Return the top element of the stack without removing it

stack = []
stack.append(1) # Push 1 to the stack
stack.append(2) # Push 2 to the stack
stack.append(3) # Push 3 to the stack
print(stack) # [1, 2, 3]
print(stack[-1]) # Peek the top element of the stack, 3
print(stack.pop()) # Pop the top element of the stack, 3

#Poping on an empty stack will raise an IndexError, so we need to check if the stack is empty before popping.
#push, pop, and peek are O(1) operations because we only need to change the pointer of the top element of the stack.

#Stack examples
# Back button
# The call stack in programming languages
# - The function that is called last is the first one to be executed when the function returns.

#infiite recursion will cause a stack overflow error because the call stack has a limited size.