data = 4,5,1,2,0,4
freq ={}
for num in data:
    freq[num] = freq.get (num,0) +1
for num in data:
    if freq[num] == 1:
        print(num)
        break