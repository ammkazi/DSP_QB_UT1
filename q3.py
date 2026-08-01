# create and perform operations on a tuple

'''
what is tuple in python?
a tuple in Python is a collection data type that is ordered, 
immutable (unchangeable), and allows duplicate elements.

it can contain elements of different data types,
including numbers, strings, and even other tuples.
'''

numbers = (10, 20, 30, 40, 50)
print("Original tuple:", numbers)

# Accessing elements in a tuple
print("Element at index 2:", numbers[2])

# Slicing a tuple
print("Slicing from index 1 to 3:", numbers[1:4])

# numbers[0] = 100  
# This will raise an error because tuples are immutable