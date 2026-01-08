def occurs(num,arr):
    for x in arr:
        if x == num:
            return True
    return False

arr = [15,38,7,23,14]
num = 23

print(f"Number: {num}")
print(f"Array: {arr}")
print("Result:", f"number {num} appears in the array" if occurs(num, arr) else f"number {num} doesn't appear in the array")