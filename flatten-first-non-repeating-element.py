data = [[1,2],[3,4],[5,6],[7,8]]
flat_list=[]
for item in data:
    if isinstance(item,list):
        for i in item:
            flat_list.append(i)
        else:
            flat_list.append(item)
print(flat_list)

