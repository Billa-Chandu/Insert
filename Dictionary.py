# Dictionary
from functions import add

student = {
    "name" : "Rahul",
    "age" : 22,
    "course" : "Python"
}
print(student)
print(student.get("name"))
print(student["course"])


print(student.keys())
print(student.values())
print(student.items())

# Add a new key value pair
student["city"] = "Hyderabad"
print(student)

#update the data
student["age"] = 25
print(student)

# to delete any value using key
del student["city"]
print(student)

#removed = student.pop("age")
#print(removed)

print(student.items())

# Keys in iteration

for key in student.keys():
    print(key)

# Values Iteration
for value in student.values():
    print(value)

# Loop through key-value pairs
for key, value in student.items():
    print(key,value)

