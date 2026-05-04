input = [10, 20 , 4, 45, 99]
unique_data = list(set(input))
unique_data.sort()
second_largest = unique_data[-2]
print(second_largest)

data2= [10, 5, 9, 99, 45]
largest = second_largest1 = float("-inf")
for num in data2:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
    print(second_largest)

data3= [10, 5, 9, 99, 45, 55]
print(sorted((set(data3)))[-2])