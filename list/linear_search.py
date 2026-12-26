# Linear search checks every item in a list one by one

# for i in range(10):
#     if my_list[i] == target: return i

# Python’s in operator uses linear search for lists and tuples, 
# taking O(n) time in the worst case.
# - List or tuple: Searches elements in sequence time: O(n)
# - Set: Uses a hash table	O(1) average
# - Dictionary: Checks whether a key exists using a hash table
# // bisect — Array bisection algorithm

# Binary search is extremely fast but requires a sorted list.
# Requires sorted list
# 1. Look at middle
# 2. Too high? Look left.
# 3. Too low? Look right.

from bisect import bisect_left


def index(a, x):
    'Locate the index of the value exactly equal to x'
    i = bisect_left(a, x)

    if i != len(a) and a[i] == x:
        return i
    raise ValueError

nums = [-1,0,3,5,9,12]
target = 9
index(nums, target)  # >>> 4

## Sorting Basics
# Python's .sort() and sorted() use a highly 
# optimized algorithm called Timsort.
# *Sorting is like organizing a bookshelf. You take a random pile of books and arrange them by the first letter of the author's name so you can find them easily later.
nums = [3, 1, 4]
print('sorted:', sorted(nums))
print(nums)

nums.sort()
print('sort in memory:', nums)

## Efficiency (Big O)
# Big O notation measures how an algorithm's runtime 
# grows as the input size increases. 
# Big O is like measuring the fuel efficiency of a car. 
# We don't care how fast it goes on one trip, but how much 
# more fuel it needs when the cargo gets 10x heavier.

# ref.: https://blog.charltonsmith.nyc/binary-search-olog-n

## Time complexity of operations on built-in types
# https://docs.python.org/3/builtins/time-complexity.html
# We use Big O notation to describe how the running time of an operation grows with the size of its inputs

# list - mutable sequences
l = ['copy', 'append', 'pop', 'insert', 'get item', 'set item' \
'delete item', 'iteration', 'get slice', 'set slice', 'delete slice' \
'extend', 'sort', 'concatenate', 'multiply', 'x in l', 'min/max', 'get lenght']

print('>>> O(1)')
print('len(l):', len(l))

l[5] = 'get item and set item its O(1)'
print('l[k] and l[k] = x:', l[5])

l.append('append its O(1)')
print('l.append(x):', l[-1] )

print('>>> O(n log n)')

l.sort()
print('l.sort():', l[:3], l[-3:])

import math
n = len(l)  # 1000000 -> 6 * 10^6
print('log of len(l):', f'O({n}*log {n}) = {n * math.log(n, 10)}')
# ref.: https://www.w3schools.com/python/ref_math_log.asp

print('>>> O(n)')
print('l.copy():', l.copy()[n-7:n-4])
print('x in l:', 'x in l' in l)
print('min(l)/max(l):', min(l), '//', max(l))

print('>>> O(j - i)')
print('l[i:j]:', f'O({(n-4)} - {(n-7)})')
