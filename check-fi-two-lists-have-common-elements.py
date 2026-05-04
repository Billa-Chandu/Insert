l1=[1,2,3,4,5]
l2=[2,3,4,6,7,8]
l3= set(l1) & set(l2)
if l3:
    print("Yes")
else:
    print("No")