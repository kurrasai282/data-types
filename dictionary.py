
#Creating a dictionary
student = {
    "id": 101,
    "name": "Sai",
    "age": 23,
    "course": "Python",
    "marks": 85
}

print(student)
# Accessing elements
print("\n--- Accessing Elements ---")
print("Student ID:", student["id"])
print("Student Name:", student["name"])
print("Student Age:", student.get("age"))
print("Student Marks:", student.get("marks"))

# Adding elements
print("\n--- Adding Elements ---")
student["city"] = "Kadapa"
student["email"] = "sai@gmail.com"
print(student)

# Updating elements
print("\n--- Updating Elements ---")
student["age"] = 24
student.update({"marks": 90, "course": "Python FastAPI"})
print(student)

# Dictionary keys
print("\n--- Keys ---")
print(student.keys())

# Dictionary length
print("\n--- Dictionary Length ---")
print(len(student))

#Removing elements using pop()
print("\n--- Pop ---")
student.pop("age")
print(student)

# Nested dictionary
print("\n--- Nested Dictionary ---")
students = {
    "student1": {
        "name": "Sai",
        "marks": 90
    },
    "student2": {
        "name": "Venu",
        "marks": 85
    }
}

print(students)
print(students["student1"]["name"])
print(students["student2"]["marks"])

# Clearing dictionary
print("\n--- Clear Dictionary ---")
student.clear()
print(student)