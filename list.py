

# Creating a list
numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print("Original List:", numbers)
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

# List Slicing
print("\n--- List Slicing ---")
print(numbers[1:4])
print(numbers[2:6])
print(numbers[:4])
print(numbers[3:])
print(numbers[:])
print(numbers[::2])
print(numbers[1::2])
print(numbers[::-1])

# Double Slicing
print("\n--- Double Slicing ---")
print(numbers[1:7][1:4])
print(numbers[1:7][::2])
print(numbers[::2][1:3])
print(numbers[::-1][1:5])
print(numbers[1:7][::-1])

# Updating Elements
print("\n--- Updating ---")
numbers[1] = 200
print(numbers)

numbers[2:4] = [300, 400]
print(numbers)

# Adding Elements
print("\n--- Adding Elements ---")
numbers.append(90)
print(numbers)

numbers.insert(1, 15)
print(numbers)

numbers.extend([100, 110])
print(numbers)


# Removing Elements
print("\n--- Removing Elements ---")
numbers.remove(15)
print(numbers)

removed = numbers.pop()
print("Popped Element:", removed)
print(numbers)

del numbers[0]
print(numbers)

# List Methods
print("\n--- List Methods ---")
numbers.append(200)
print("Count:", numbers.count(200))

print("Index:", numbers.index(300))

numbers.sort()
print("Sorted:", numbers)

numbers.reverse()
print("Reversed:", numbers)

copy_list = numbers.copy()
print("Copied List:", copy_list)

# Membership Operators
print("\n--- Membership ---")
print(300 in numbers)
print(500 in numbers)
print(500 not in numbers)

# Concatenation
print("\n--- Concatenation ---")
a = [10, 20, 30]
b = [40, 50, 60]

print(a + b)

# Repetition
print("\n--- Repetition ---")
print(a * 2)

# Nested Lists
print("\n--- Nested Lists ---")
students = [
    ["Sai", 22],
    ["Venu", 23],
    ["Anil", 24]
]

print(students)
print(students[0])
print(students[0][0])
print(students[1][1])

# List Iteration
print("\n--- For Loop ---")
for value in numbers:
    print(value)

# List Comprehension
print("\n--- List Comprehension ---")
squares = [x * x for x in numbers]
print("Squares:", squares)

even = [x for x in numbers if x % 2 == 0]
print("Even Numbers:", even)

# Clear List
print("\n--- Clear ---")
numbers.clear()
print(numbers)
