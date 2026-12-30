
# Creating a Tuple
numbers = (10, 20, 30, 40, 50, 60, 70, 80)

print( numbers)
print("Data Type:", type(numbers))
# Positive Indexing
print("\n--- Positive Indexing ---")

print(numbers[0])
print(numbers[1])
print(numbers[3])
# Negative Indexing
print("\n--- Negative Indexing ---")

print(numbers[-1])
print(numbers[-2])
print(numbers[-3])

# Tuple Slicing
print("\n--- Tuple Slicing ---")
print(numbers[1:4])
print(numbers[2:6])
print(numbers[:4])
print(numbers[3:])
print(numbers[:])
print(numbers[::2])
print(numbers[1::2])
print(numbers[::-1])

# Tuple Concatenation
print("\n--- Tuple Concatenation ---")

a = (10, 20, 30)
b = (40, 50, 60)

print(a + b)

# Tuple Methods
print("\n--- Tuple Methods ---")

values = (10, 20, 30, 20, 40, 20)

print("Count:", values.count(20))
print("Index:", values.index(30))

# Tuple Length
print("\n--- Tuple Length ---")

print(len(numbers))

# Nested Tuple
print("\n--- Nested Tuple ---")

students = (
    ("Sai", 22),
    ("Venu", 23),
    ("Anil", 24)
)

print(students)
print(students[0])
print(students[0][0])
print(students[1][1])

# Tuple with Different Data Types
print("\n--- Different Data Types ---")

data = (10, "Sai", 20.5, True)

print(data)

# 18. Convert Tuple into List
print("\n--- Tuple to List ---")

my_list = list(numbers)

print(my_list)
print(type(my_list))

# Convert List into Tuple
print("\n--- List to Tuple ---")

new_tuple = tuple(my_list)

print(new_tuple)
print(type(new_tuple))

# Minimum, Maximum and Sum
print("\n--- Built-in Functions ---")

print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))
