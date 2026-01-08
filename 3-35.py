m1 = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
]
m2 = [
    [1,2,3,4,5],
    [6,7,8,9,0],
    [5,6,7,8,9],
]

def transpose_matrix(m):
    return [
        [m[i][j] for i in range(len(m))] for j in range(len(m[0]))
    ]

def print_matrix(m):
    for row in m:
        for v in row:
            print(v, end=' ')
        print()

print_matrix(transpose_matrix(m1))
print()
print_matrix(transpose_matrix(m2))