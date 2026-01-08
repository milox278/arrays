arr = [
    [-38,19],
    [5,40],
    [-7,11],
    [29,16],
]
minv = maxv = arr[0][0]
minpos = maxpos = (0,0)

for row_idx in range(len(arr)):
    for col_idx in range(len(arr[row_idx])):
        if arr[row_idx][col_idx] < minv:
            minv = arr[row_idx][col_idx]
            minpos = (row_idx, col_idx)

        if arr[row_idx][col_idx] > maxv:
            maxv = arr[row_idx][col_idx]
            maxpos = (row_idx, col_idx)

print(f"smallest value is {minv} and can be found at index {minpos}")
print(f"largest value is {maxv} and can be found at index {maxpos}")