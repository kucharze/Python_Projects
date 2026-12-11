#Balanced Brackets problem

def is_balanced(s):
    bracket_stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in "({[":
            bracket_stack.append(char)
        elif char in ")}]":
            if not bracket_stack or bracket_stack[-1] != pairs[char]:
                return False
            bracket_stack.pop()
            
    return len(bracket_stack) == 0

# Test cases
print(is_balanced("()"))  # True
print(is_balanced("()[]{}"))  # True
print(is_balanced("(]"))  # False
print(is_balanced("([)]"))  # False
print(is_balanced("{[]}"))  # True