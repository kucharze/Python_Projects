#Any()
#- Returns true if any value in given collection is true

def contains_digit(input_str):
    for char in input_str:
        if char.isdigit():
            return True
    return False

print(any(("asdf",'')))