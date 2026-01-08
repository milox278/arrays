# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
food = 0
transport = 0
utilities = 0
weeks = [0,0,0,0] #xd

for i, week in enumerate(monthly_expenses):
    for j, cost in enumerate(week):
        weeks[i] += cost
        if j == 0:
            food += cost
        elif j == 1:
            transport += cost
        elif j == 2:
            utilities += cost

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:',food)
print('Transport:',transport)
print('Utilities:',utilities)
print('Week 1:',weeks[0])
print('Week 2:',weeks[1])
print('Week 3:',weeks[2])
print('Week 4:',weeks[3])
print('---------------')
print('TOTAL:',food+transport+utilities)