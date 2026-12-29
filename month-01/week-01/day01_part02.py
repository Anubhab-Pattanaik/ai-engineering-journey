def classify_transaction(amount: int) -> str:
    if amount >= 5000:
        return "HIGH_RISK"
    elif amount >= 1000:
        return "MEDIUM_RISK"
    else:
        return "LOW_RISK"


transactions = [100, 1500, 6500, 250, 9500]

for amount in transactions:
    risk = classify_transaction(amount)
    print(f"Amount: £{amount} | Risk: {risk}")