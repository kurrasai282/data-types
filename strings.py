
# Creating a String
name = "Python Programming"

print(name)
print("Data Type:", type(name))

# Positive Indexing
print("\n--- Positive Indexing ---")
print(name[0])
print(name[1])
print(name[2])
print(name[3])

# Negative Indexing
print("\n--- Negative Indexing ---")
print(name[-1])
print(name[-2])
print(name[-3])
print(name[-4])

# String Slicing
print("\n--- String Slicing ---")
print(name[0:6])
print(name[7:18])
print(name[:6])
print(name[7:])
print(name[:])
print(name[::2])
print(name[1::2])
print(name[::-1])

# String Concatenation
print("\n--- Concatenation ---")
first = "Python"
second = "Programming"
print(first + " " + second)

# String Repetition
print("\n--- Repetition ---")
print(first * 3)

# String Length
print("\n--- Length ---")
print(len(name))

#Changing Case
print("\n--- Case Methods ---")

print(name.upper())
print(name.lower())

# Searching Methods
print("\n--- Searching Methods ---")

print(name.find("Python"))
print(name.index("Programming"))
print(name.count("m"))

# Converting String into List
print("\n--- String to List ---")

my_list = list(name)

print(my_list)

