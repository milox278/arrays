arr = [-15,8,-31,47,-2,19]

min_v = arr[0]
max_v = arr[0]
for x in arr:
    if x < min_v:
        min_v = x

    if x > max_v:
        max_v = x

print(f"min: {min_v}\nmax: {max_v}")