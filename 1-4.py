arr = [2, 3, 7, 5, 4]

#    the array
print(arr)

#    number of elements
print('Number of elements', len(arr))

#    first value
print('First value', arr[0])

#    second value
print('Second value', arr[1])

#    last value
print('Last value', arr[-1])

#    last but one value (do not use negative index values)
print('Last value v2: ', arr[4])

#    sum of the first and last value
print(f'Sum: {arr[0] + arr[-1]}')

#    middle value
print(f'Middle value: {arr[2]}')

#    all array values separated by a single space (use a loop statement)
for v in arr:
    print(v, end=' ')
