# create and perform operations on a list of numbers

'''
what is list in python?
a list in Python is a collection data type that is ordered, 
mutable (changeable), and allows duplicate elements. 
Lists are defined by enclosing elements in square brackets [] 
and can contain elements of different data types, 
including numbers, strings, and even other lists. 
Lists support various operations such as 
adding, removing, and modifying elements, 
as well as sorting and iterating through the elements.
'''

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

# Add a number to the list
numbers.append(60)
print("After appending 60:", numbers)

# Remove a number from the list
numbers.remove(30)
print("After removing 30:", numbers)

# Insert a number at a specific index
numbers.insert(2, 25)
print("After inserting 25 at index 2:", numbers)    

# Sort the list in ascending order
numbers.sort()
print("After sorting in ascending order:", numbers)

# Sort the list in descending order
numbers.sort(reverse=True)
print("After sorting in descending order:", numbers)

# clear the list
numbers.clear()
print("After clearing the list:", numbers)


'''
output 

Original list: [10, 20, 30, 40, 50]
After appending 60: [10, 20, 30, 40, 50, 60]
After removing 30: [10, 20, 40, 50, 60]
After inserting 25 at index 2: [10, 20, 25, 40, 50, 60]
After sorting in ascending order: [10, 20, 25, 40, 50, 60]
After sorting in descending order: [60, 50, 40, 25, 20, 10]
After clearing the list: []
'''