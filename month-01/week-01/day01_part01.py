name = "Anubhab"
experience = 9
current_role = "Backend Engineer"
target_role = "AI Backend Engineer"
is_active = True

print(f"Hello, {name}!")
print(f"Experience: {experience} years")
print(f"Current role: {current_role}")
print(f"Target role: {target_role}")

print(type(name))
print(type(experience))
print(type(current_role))
print(type(is_active))

transactions = [100, 250, 5000, 75, 8000]

total_amount = sum(transactions)
highest_amount = max(transactions)
lowest_amount = min(transactions)
average_amount = total_amount / len(transactions)

print(f"Total: £{total_amount}")
print(f"Highest: £{highest_amount}")
print(f"Lowest: £{lowest_amount}")
print(f"Average: £{average_amount:.2f}")