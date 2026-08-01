# what is a dictionary in python?
# how to access, delete and update values in a dictionary?

'''
1. In Python, a dictionary is a collection of key-value pairs. 
2. Each key is unique and is used to access the corresponding value. 
3. Dictionaries are mutable, meaning you can change 
their content after creation.'''

flowers = {
    "rose": "red",
    "sunflower": "yellow",
    "lily": "white",
    "tulip": "pink"
}

print("Original dictionary:", flowers)
# Accessing values
print("Color of lily:", flowers["lily"])

# Updating values
flowers["lily"] = "purple"
print("Updated Color of lily is:", flowers["lily"])

# Deleting values
del flowers["tulip"]
print("Dictionary after deletion:", flowers)