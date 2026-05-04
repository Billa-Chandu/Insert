from calendar import different_locale

set1 = {1,2,3}
set2 = {3,4,5}
print(set1)
print(set2)
result = set1.union(set2) # it doesnt add the multiple values from different sets
print("Union",result)

# intersection
result3= set1.intersection(set2)
print("Intersection",result3)

# difference
result1 = set1.difference(set2)
print("difference",result1)

result2 = set1.symmetric_difference(set2)
print("systamatic differences",result2)
