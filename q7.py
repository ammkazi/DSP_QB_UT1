# explain set operations in Python

'''
what is set in python?
A set in Python is a collection data type that is unordered,
mutable (changeable), and does not allow duplicate elements.
Sets are defined by enclosing elements in curly braces {} or by using the set() constructor.
Sets support various operations such as adding, removing, 
and checking for membership of elements,
as well as performing mathematical set operations like union, intersection, and difference.
'''

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print("Set A:", a)
print("Set B:", b)

print(a&b)  # intersection
print(a|b)  # union
print(a-b)  # difference
print(a^b)  # symmetric difference