## slicing
data = [1,2,3,4,5]
k=2
k=k % len(data)
print(len(data))
rotated_data = data[-k:] + data[:-k]
print(rotated_data)

# for loop
data = [1,2,3,4,5]
k=2
for i in range(k):
    last = data.pop()
    data.insert(0,last)
print(data)
