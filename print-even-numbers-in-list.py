#if loop statement
import numbers

user=float(input("Enter a number: "))
if user % 2 ==0:
    print("Even number")
else:
    print("Odd number")

#for loop statement

list = [1,2,3,4,5,6,7,8,9]
print("Even number")
for number in list:
    if number % 2 == 0:
        print(number)

#list comprehention method

even_nums =[number for number in list if number % 2 == 0]
print(f"Even numbers: {even_nums}")