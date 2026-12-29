transactions = [
    120, 450, 1500, 8500,
    200, 6700, 90, 3200
]

total_amount = sum(transactions)
transaction_count = len(transactions)

average_amount = (
    total_amount / transaction_count
    if transaction_count else 0
)

highest_amount = max(transactions, default=None)
lowest_amount = min(transactions, default=None)

high_value_count = sum(
    1 for amount in transactions if amount > 5000
)

filtered_transactions = [
    amount for amount in transactions if amount > 1000
]

print(f"Total: £{total_amount:,.2f}")
print(f"Average: £{average_amount:,.2f}")
print(f"Highest: {highest_amount}")
print(f"Lowest: {lowest_amount}")
print(f"Transaction count: {transaction_count}")
print(f"Transactions above £5000: {high_value_count}")
print(f"Transactions above £1000: {filtered_transactions}")