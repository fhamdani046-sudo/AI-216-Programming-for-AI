# task1_expense_tracker.py

"""
This program calculates daily expenses and checks if they exceed budget.
"""

food = 700
transport = 400
stationery = 300

total = food + transport + stationery

print("Total Expense:", total)

if total > 1500:
    print("Budget exceeded!")
else:
    print("Within budget.")