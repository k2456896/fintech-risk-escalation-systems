# Fintech Risk and Escalation System

# Synthetic transaction data
transactions = [
    {"id": 1, "amount": 50, "new_device": False, "unusual_location": False},
    {"id": 2, "amount": 1500, "new_device": True, "unusual_location": False},
    {"id": 3, "amount": 5000, "new_device": True, "unusual_location": True},
    {"id": 4, "amount": 200, "new_device": False, "unusual_location": True},
    {"id": 5, "amount": 800, "new_device": False, "unusual_location": False}
]
# Calculate transaction risk score and record reasons
def assess_risk(transaction):
    risk_score = 0
    reasons = []

    if transaction["amount"] >= 1000:
        risk_score += 2
        reasons.append("High transaction amount")

    if transaction["new_device"]:
        risk_score += 2
        reasons.append("Unrecognised device")

    if transaction["unusual_location"]:
        risk_score += 3
        reasons.append("Unusual transaction location")

    if not reasons:
        reasons.append("No risk indicators identified")

    return risk_score, reasons
# Determine the appropriate action
def determine_action(risk_score):
    if risk_score >= 5:
        return "Escalate to human review"

    elif risk_score >= 2:
        return "Request additional verification"

    else:
      return "Approve transaction"
# Generate customer communication
def customer_message(action):
    if action == "Approve transaction":
        return "Your transaction has been approved."

    elif action == "Request additional verification":
        return "Please verify your identity to continue with your transaction."

    else:
        return "Your transaction requires further review. We will notify you when an update is available."
# Process each transaction
for transaction in transactions:
    risk_score, reasons = assess_risk(transaction)
    action = determine_action(risk_score)

    print(f"Transaction ID: {transaction['id']}")
    print(f"Amount: £{transaction['amount']}")
    print(f"Risk Score: {risk_score}")
    print(f"Reasons: {', '.join(reasons)}")
    print(f"Decision: {action}")
    print(f"Customer Message: {customer_message(action)}")
    print("-" * 40)

# Test decision-making functionality
assert determine_action(0) == "Approve transaction"
assert determine_action(1) == "Approve transaction"
assert determine_action(2) == "Request additional verification"
assert determine_action(4) == "Request additional verification"
assert determine_action(5) == "Escalate to human review"
assert determine_action(7) == "Escalate to human review"

print("All decision-making tests passed.")
