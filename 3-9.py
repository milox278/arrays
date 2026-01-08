def compare(a, b):
    if len(a) != len(b):
        return False

    for i in range(len(a)):
        if a[i] != b[i]:
            return False

    return True

test_data = [
    (["water","book","sky"], ["water","book","sky"]),
    ([True,False], [True,False,True]),
    ([5,3,1], [5,3,1]),
    ([3,2,1], [3,2])
]

for a, b in test_data:
    print(f"Array1: {a}")
    print(f"Array2: {b}")
    print(f"Comparison: {"arrays are the same" if compare(a, b) else "arrays are different"}\n")