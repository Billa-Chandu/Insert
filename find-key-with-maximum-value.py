data = {"a":3,"b":5,"c":10}
max_value=0
max_key=None
for key,value in data.items():
    if value>max_value:
        max_value=value
        max_key=key
print(max_key)