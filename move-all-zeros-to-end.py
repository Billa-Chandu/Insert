import dataclasses

input = [1,0,4,3,0,2,0]
i =0
for num in input:
    if num != 0:
        input[i] = num
        i+=1
for j in range(i,len(input)):
    input[j] = 0
print(input)

data = [0,1,4,3,0,5,0]
non_zero =[]
zero_count=0
for num in data:
    if num == 0:
        zero_count+=1
    else:
        non_zero.append(num)
result = non_zero + [0] * zero_count
print(result)