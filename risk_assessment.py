# Fintech Risk and Escalation System

# Synthetic transaction data
transactions = [
    {"id": 1, "amount": 50, "new_device": False, "unusual_location": False},
    {"id": 2, "amount": 1500, "new_device": True, "unusual_location": False},
    {"id": 3, "amount": 5000, "new_device": True, "unusual_location": True},
    {"id": 4, "amount": 200, "new_device": False, "unusual_location": True},
    {"id": 5, "amount": 800, "new_device": False, "unusual_location": False}
]
# Calculate transaction risk score
def assess_risk(transaction):
    risk_score = 0

    if transaction["amount"] >= 1000:
        risk_score += 2

    if transaction["new_device"]:
        risk_score += 2

    if transaction["unusual_location"]:
        risk_score += 3

    return risk_score

# Determine the appropriate action
def determine_action(risk_score):
    if risk_score >= 5:
        return "Escalate to human review"

    elif risk_score >= 2:
        return "Request additional verification"

    else:
      return "Approve transaction"

# Process each transaction
for transaction in transactions:
    risk_score = assess_risk(transaction)
    action = determine_action(risk_score)

    print(f"Transaction ID: {transaction['id']}")
    print(f"Amount: £{transaction['amount']}")
    print(f"Risk Score: {risk_score}")
    print(f"Decision: {action}")
    print("-" * 40)
