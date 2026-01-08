matrix = [
   [0,0,0],
   [0,0,0],
   [0,0,0]
]

for i in range(len(matrix)):
    matrix[i][i] = 1
    for v in matrix[i]:
        print(v, end=' ')
    print()