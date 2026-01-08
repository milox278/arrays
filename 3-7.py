names = ["Genowefa","Onufry","Celestyna","Alojzy","Pankracy"]
longest = names[0]
for n in names:
    if len(n) > len(longest):
        longest = n
print(f"Names: {names}")
print(f"Longest: {longest}")