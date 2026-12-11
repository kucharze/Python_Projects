#Balanced Brackets problem

def is_balanced(s):
    bracket_stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in pairs.values():  # If it's an opening bracket
            bracket_stack.append(char)
        elif char in pairs.keys():  # If it's a closing bracket
            if not bracket_stack or bracket_stack[-1] != pairs[char]:
                return False
            bracket_stack.pop()