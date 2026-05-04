from Union import result

data = [1,2,2,2,3,3,4,4]
freq={}
result={}
freq[num] = freq.get(num,0) + 1

for num,count in freq.items():
    if count not in data:
        result[count]=[]
        result[count].append(num)
print(result)