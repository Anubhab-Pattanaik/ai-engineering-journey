customer = {
    "customer_id": 101,
    "name": "Anubhab",
    "balance": 10000,
    "is_active": True
}


def validate_transaction(
    customer: dict,
    amount: int
) -> str:

    if not customer["is_active"]:
        return "ACCOUNT_INACTIVE"

    if amount <= 0:
        return "INVALID_AMOUNT"

    if amount > customer["balance"]:
        return "INSUFFICIENT_BALANCE"

    if amount > 5000:
        return "MANUAL_REVIEW"

    return "APPROVED"


amounts = [100, -50, 0, 6000, 12000, 2500, 5000]

for amount in amounts:
    result = validate_transaction(customer, amount)
    print(f"Amount: £{amount} | Status: {result}")


inactive_customer = {
    **customer,
    "is_active": False
}

print(validate_transaction(inactive_customer, 100))