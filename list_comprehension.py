# list comprehension
numbers = [1,2,3,4,5,6,7,8,9]
squares = [x*x for x in numbers]
print(squares)

#list comprehension with condition
even = [x for x in numbers if x % 2 == 0]
print(even)

# list of strings
names = ["rahul", "sneha"]
upper_names = [name.upper() for name in names]
print(upper_names)

llower_names = [upper_name.lower() for upper_name in upper_names]
print(llower_names)
