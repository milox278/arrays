arr = [7,9,2,4,5,6]
ev = [x for x in arr if x % 2 == 0]
od = [x for x in arr if x % 2 != 0]
print(ev + od)