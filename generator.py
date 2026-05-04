def my_geneator():
    yield 1
    yield 2
    yield 3
gen = my_geneator()
for num in gen:
    print(num)
#print(next(gen))