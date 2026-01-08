arr = [[1,2,3,4],[5,6,7,8]]
for row in arr:
    print(row)

# or

for row in arr:
    for v in row:
        print(v, end=' ')
    print()