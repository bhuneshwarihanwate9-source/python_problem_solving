user = input("Enter your name: ")

amount = int(input("How many expenses did you have today? "))

total_expenses = 0
highest = 0

for i in range(amount):
    spent = float(input(f"Expense {i + 1}: "))

    total_expenses += spent

    if spent > highest:
        highest = spent

average = total_expenses / amount

print(f"\nHello dear, {user}\n your expenses data is here.")
print(f"Total Expense: {total_expenses}")
print(f"Average Expense: {average}")
print(f"Highest Expense: {highest}")