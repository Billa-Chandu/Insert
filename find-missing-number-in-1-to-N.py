def find_missing_number(arr,n):
    expected_number = n * (n+1)//2
    actual_number = sum(arr)
    return expected_number-actual_number
arr = [1,2,4,5,6,7,8,9]
n= 9
print(find_missing_number(arr,n))