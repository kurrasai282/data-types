
# Creating a set
numbers = {10, 20, 30, 40, 50}

print(numbers)

# Creating a set with duplicate values
print("\n--- Duplicate Values ---")
values = {10, 20, 20, 30, 30, 40}

print(values)

# Creating an empty set
print("\n--- Empty Set ---")
empty_set = set()

print(empty_set)

# Adding a single element
print("\n--- Add ---")
numbers.add(60)

print(numbers)

# Adding multiple elements
print("\n--- Update ---")
numbers.update([70, 80, 90])

print(numbers)

# Removing an element using remove()
print("\n--- Remove ---")
numbers.remove(20)

print(numbers)

# Removing an element using discard()
print("\n--- Discard ---")
numbers.discard(30)

print(numbers)

# Removing a random element using pop()
print("\n--- Pop ---")
removed_value = numbers.pop()

print("Removed Value:", removed_value)
print(numbers)

# Checking an element
print("\n--- Membership ---")
print(40 in numbers)
print(100 in numbers)
print(100 not in numbers)

# Finding set length
print("\n--- Length ---")
print(len(numbers))


# Union
print("\n--- Union ---")
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

print(set1.union(set2))

# Intersection
print("\n--- Intersection ---")
print(set1.intersection(set2))
print(set1 & set2)

# Difference
print("\n--- Difference ---")
print(set1.difference(set2))
print(set1 - set2)

# Clear
print("\n--- Clear ---")
numbers.clear()

print(numbers)