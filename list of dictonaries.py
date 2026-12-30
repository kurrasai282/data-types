

# Creating a list of dictionaries
employees = [
    {"emp_id": 101, "name": "Sai", "age": 23,
     "department": "Python", "salary": 30000},

    {"emp_id": 102, "name": "Ravi", "age": 24,
     "department": "Java", "salary": 35000},

    {"emp_id": 103, "name": "Kumar", "age": 25,
     "department": "Testing", "salary": 40000}
]

print( employees)

# Accessing elements using index
print("\n--- Accessing Dictionaries ---")
print(employees[0])
print(employees[1])
print(employees[2])

#  Accessing individual values
print("\n--- Accessing Values ---")
print(employees[0]["name"])
print(employees[1]["department"])
prinnt(employees[2]["salary"])

# Adding a new employee
print("\n--- Adding Employee ---")
employees.append({
    "emp_id": 104,
    "name": "Rahul",
    "age": 26,
    "department": "SQL",
    "salary": 45000
})

print(employees)


