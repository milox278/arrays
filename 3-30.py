table = [
    [0,0,0,0,0],
    [0,0,0,0,0],
    [0,0,0,0,0],
    [0,0,0,0,0],
    [0,0,0,0,0],
]

for row in range(len(table)):
    for col in range(len(table[row])):
        table[row][col] = (row+1) * (col+1)

for row in table:
    print(row)