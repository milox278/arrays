def identity_matrix(n):
    return [
        [1 if i == j else 0 for j in range(n)] for i in range(n)
    ]

def print_matrix(m):
    for row in m:
        for v in row:
            print(v, end=' ')
        print()

print_matrix(identity_matrix(3))
print_matrix(identity_matrix(5))
print_matrix(identity_matrix(8))