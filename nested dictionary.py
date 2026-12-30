# nested dictionary
students = {
    "student1": {
        "id": 101,
        "name": "Sai",
        "age": 23,
        "course": "Python",
        "marks": 85
    },

    "student2": {
        "id": 102,
        "name": "Venu",
        "age": 24,
        "course": "Java",
        "marks": 90
    },

    "student3": {
        "id": 103,
        "name": "Ravi",
        "age": 22,
        "course": "SQL",
        "marks": 80
    }
}

print(students)

#nested dictionary access
print(students["student1"]["name"])
print(students["student2"]["course"])
print(students["student3"]["marks"])

#nested dictionary get method
# 3. Accessing using get()
print("\n--- Get Method ---")
print(students.get("student1"))
print(students["student1"].get("name"))
print(students.get("student4", "Student Not Found"))

# Adding a new student
print("\n--- Adding Student ---")
students["student4"] = {
    "id": 104,
    "name": "Kiran",
    "age": 25,
    "course": "FastAPI",
    "marks": 95
}
print(students)

