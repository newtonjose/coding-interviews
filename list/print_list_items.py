my_list = [1] * 5

# Using print() with * operator
print(*my_list, sep='\n')
print(*my_list, sep =', ')

# Using Negative Indexing
print(my_list[-1])
print(my_list[-3])

# List Slicing
slicing = [10, 20, 30, 40, 50]

print(slicing[1:4])
print(slicing[:3])
print(slicing[2:])

fruits = ['apple', 'banana', 'cherry']

# Inserting an element at a specific position
fruits.insert(1, 'bilberry')
print(fruits)

# Removing a particular element
fruits.remove('banana')
print('Removing: ', fruits)

# Define a list and a string
my_list = [1, 2, 3, 4, 5]
my_string = "Hello"

# Slicing: my_list[start:end], `start` inclusive, `end` exclusive
slice_list = my_list[2:4] # [3, 4]
slice_string = my_string[1:3] # "el"

# Concatenation: my_list + another_list
concatenate_list = my_list + [6, 7, 8] # [1, 2, 3, 4, 5, 6, 7, 8]
concatenate_string = my_string + ", world!" # "Hello, world!"

# Repetition: my_string * n # 
repeat_string = my_string * 2 # "HelloHello"

# Finding the first occurrence of an element in a list or a string
# Note that if the element is not found, `index` throws an exception
# So we should initially check the existence by the operator `in`,
# Then use the `index` method if it exists using the `if-else` construction.
# If the element is not found, the indices are assigned to `-1`
found_1_in_list = 1 in my_list # Returns: True
found_8_in_list = 8 in my_list # Returns: False
found_in_string = 'l' in my_string.lower() # Returns True
index_1_in_list = my_list.index(1) if found_1_in_list else -1 # Returns: 0
index_8_in_list = my_list.index(8) if found_8_in_list else -1 # Returns: -1
index_in_string = my_string.lower().index('l') if found_in_string else -1 # Returns: 2

# Sorting items in a list
sorted_list = sorted(my_list, reverse=True) # [5, 4, 3, 2, 1]