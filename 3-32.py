def print_arr(arr):
    for row in arr:
        print(row)
    print()

arr = [
    [1,2,3,4,5],
    [6,7,8,9,0],
    [5,6,7,8,9],
]
print("before:")
print_arr(arr)
arr[0], arr[-1] = arr[-1], arr[0]
print("after:")
print_arr(arr)