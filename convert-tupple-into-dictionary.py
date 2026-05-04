data = [(1,"Rahul"), (2,"Venkat",(3,"Rahul"))]
result ={}
for item in data:
    result[item[0]] = item[1]
print(result)