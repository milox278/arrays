def bubblesort(a):
    n = len(a)
    for i in range(n):
        for j in range(n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    return a

print(bubblesort([7,3,9,1]))
print(bubblesort([9,8,7,6]))
print(bubblesort([5,2,9,2]))