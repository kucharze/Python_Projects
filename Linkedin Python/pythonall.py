#All() function
#Returns true if all inputed values return a true value
#False otherwise

#iterable
# - Anything you can loop over using a for loop
# - Eg - lists, tuples, strings, sets, and dictionaries

# def valid_rgbs(rgb):
#     '''Recieves (r,g,b) tuple,
#         Checks if each rgb int is within (0, 255)
#     '''
#     for val in rgb:
#         if not 0 <= val <= 255:
#             return False

#     return True


#This version will use a list comprehension and all function
# all(condition(item) for item in iterable)

def valid_rgbs(rgb):
    '''Recieves (r,g,b) tuple,
        Checks if each rgb int is within (0, 255)
    '''

    return all([0 <= val <= 255 for val in rgb])