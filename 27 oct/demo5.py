# Initialize a list of numbers
numbers = [40, 10, 30, 20]
print("Original list:", numbers)

# 1. append(): Adds an element to the end of the list
numbers.append(50)
print("After append(50):", numbers)

# 2. insert(): Inserts an element at a specific index (index 1 here)
numbers.insert(1, 15)
print("After insert(1, 15):", numbers)

# 3. remove(): Removes the first occurrence of a specific value
numbers.remove(30)
print("After remove(30):", numbers)

# 4. sort(): Sorts the list in ascending order
numbers.sort()
print("After sort():", numbers)

# 5. pop(): Removes and returns the last element (or element at a given index)
removed_item = numbers.pop()
print("After pop():", numbers)
print("Popped item:", removed_item)
