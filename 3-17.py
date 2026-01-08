t = (50,20,40,50,30,50)

val = 50
count = 0
for x in t:
    if x == val:
        count+=1

print(f"Tuple: {t}")
print(f"Value: {val}")
print(f"Number of occurrences: {count}")