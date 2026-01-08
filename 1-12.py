categories = ["Food", "Transport", "Rent", "Entertainment"]
expenses = [500, 150, 1000, 200]

most = 0
most_index = 0
elem_count = len(categories) # we could use any array if they match item count
for i, expense in enumerate(expenses):
    if expense > most:
        most = expense
        most_index = i

print(f"Most expensive category is: {categories[most_index]} with cost: {expenses[most_index]}")
