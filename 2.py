name = input("Enter your name: ")

goal = float(input("Enter daily water goal (L): "))

times = int(input("How many times did you drink water today? "))

total_water = 0

for i in range(times):
    amount = float(input(f"Drink {i+1}: "))
    total_water += amount

remaining = max(0, goal - total_water)

print(f"\nHello {name}")
print(f"Your Goal: {goal} L")
print(f"Consumed: {total_water} L")
print(f"Remaining: {remaining} L")

if total_water >= goal:
    print("Congratulations! You achieved your daily goal.")
else:
    print("You need more water today.")