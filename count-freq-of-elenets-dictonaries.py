data = [1,2,2,3,3,1]
freq = {}
for item in data:
    if item not in freq:
        freq[item] = 1
    else:
        freq[item] += 1
print(freq)