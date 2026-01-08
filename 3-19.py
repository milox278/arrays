arr = [12.5,3.8,9.1,14.6,2.1]
limit = int(input("Enter value: "))
count = sum(1 for x in arr if x > limit)
print(f"number of elements greater than {limit}: {count}")