def print_arr(arr):
    for row in arr:
        print(row)
    print()

arr = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
]

print("before:")
print_arr(arr)

for row in arr:
    row[0], row[-1] = row[-1], row[0]

print("after:")
print_arr(arr)