m1 = [
    [2,3],
    [1,5],
]
m2 = [
    [5,0,3,7,5],
    [9,0,9,1,2],
]
m3 = [
    [2,1],
    [3,5],
    [7,4],
    [2,6],
]

def flatten(arr):
    one = []
    for row in arr:
        for v in row:
            one.append(v)
    return one

print(flatten(m1))
print(flatten(m2))
print(flatten(m3))