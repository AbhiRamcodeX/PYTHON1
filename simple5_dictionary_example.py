# Student details using a dictionary
student = {"name": "Ravi", "roll": 101, "branch": "ECE"}

print("Student:", student)
print("Name   :", student["name"])

student["age"] = 20
print("After adding age:", student)

for key in student:
    print(key, "=", student[key])
