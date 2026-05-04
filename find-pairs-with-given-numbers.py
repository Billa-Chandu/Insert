#loop
data = [2,4,3,5,7,8,9]
target=7
for i in range(len(data)):
    for j in range(i+1,len(data)):
        if data[i]+ data[j] == target:
            print(data[i],data[j])
