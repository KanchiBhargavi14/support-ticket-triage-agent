import json


def triage_ticket(subject, description):
    """
    Classifies a support ticket based on simple rules.
    """

    text = (subject + " " + description).lower()

    # Default values
    category = "Other"
    urgency = "Low"
    routing_team = "General IT Support"
    confidence = 0.50

    # Category detection
    if any(word in text for word in ["laptop", "computer", "keyboard", "mouse", "monitor"]):
        category = "Hardware"
        routing_team = "Hardware Support"
        confidence = 0.95

    elif any(word in text for word in ["wifi", "wi-fi", "internet", "network", "connection"]):
        category = "Network"
        routing_team = "Network Support"
        confidence = 0.95

    elif any(word in text for word in ["password", "login", "sign in", "account"]):
        category = "Account"
        routing_team = "Identity & Access Team"
        confidence = 0.95

    elif any(word in text for word in ["application", "software", "app", "crash", "error"]):
        category = "Software"
        routing_team = "Application Support"
        confidence = 0.90

    elif any(word in text for word in ["phishing", "suspicious email", "hack", "security"]):
        category = "Security"
        routing_team = "Security Team"
        confidence = 0.95

    # Urgency detection
    if any(word in text for word in ["server down", "production down", "data breach", "critical"]):
        urgency = "Critical"

    elif any(word in text for word in ["urgent", "immediately", "meeting", "cannot work", "not working"]):
        urgency = "High"

    elif any(word in text for word in ["problem", "issue", "error"]):
        urgency = "Medium"

    else:
        urgency = "Low"

    # Human review
    human_review = confidence < 0.70

    result = {
        "subject": subject,
        "category": category,
        "urgency": urgency,
        "confidence": confidence,
        "routing_team": routing_team,
        "human_review": human_review
    }

    return result


# Test ticket
subject = "Laptop not working"
description = "My laptop is not turning on and I cannot work."

result = triage_ticket(subject, description)

print(json.dumps(result, indent=4))