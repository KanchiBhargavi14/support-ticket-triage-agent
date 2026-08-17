import pandas as pd
import os


# ==========================================
# SUPPORT TICKET TRIAGE FUNCTION
# ==========================================

def triage_ticket(ticket_id, subject, description):

    # Combine subject and description
    ticket_text = (str(subject) + " " + str(description)).lower()

    # Default values
    category = "Other"
    urgency = "Low"
    confidence = 0.50
    routing_team = "General IT Support"

    # ======================================
    # CATEGORY DETECTION
    # ======================================

    # 1. SECURITY
    # Check security first because suspicious emails
    # should go to the Security Team.
    if any(word in ticket_text for word in [
        "phishing",
        "suspicious email",
        "suspicious",
        "malware",
        "hack",
        "security"
    ]):
        category = "Security"
        routing_team = "Security Team"
        confidence = 0.95

    # 2. INFRASTRUCTURE
    elif any(word in ticket_text for word in [
        "server down",
        "server is down",
        "production server",
        "server outage",
        "server completely down"
    ]):
        category = "Infrastructure"
        routing_team = "Infrastructure Support"
        confidence = 0.95

    # 3. HARDWARE
    elif any(word in ticket_text for word in [
        "laptop",
        "computer",
        "keyboard",
        "mouse",
        "monitor",
        "printer"
    ]):
        category = "Hardware"
        routing_team = "Hardware Support"
        confidence = 0.95

    # 4. NETWORK
    elif any(word in ticket_text for word in [
        "wifi",
        "wi-fi",
        "internet",
        "network",
        "vpn"
    ]):
        category = "Network"
        routing_team = "Network Support"
        confidence = 0.95

    # 5. ACCOUNT
    elif any(word in ticket_text for word in [
        "password",
        "login",
        "log in",
        "sign in",
        "account"
    ]):
        category = "Account"
        routing_team = "Identity & Access Team"
        confidence = 0.95

    # 6. SOFTWARE
    elif any(word in ticket_text for word in [
        "application",
        "software",
        "app",
        "crash",
        "crashing",
        "error"
    ]):
        category = "Software"
        routing_team = "Application Support"
        confidence = 0.90

    # ======================================
    # URGENCY DETECTION
    # ======================================

    # Critical tickets
    if any(word in ticket_text for word in [
        "server down",
        "server is down",
        "production down",
        "production server",
        "server outage",
        "data breach",
        "critical"
    ]):
        urgency = "Critical"

    # High priority tickets
    elif any(word in ticket_text for word in [
        "urgent",
        "immediately",
        "emergency",
        "cannot work",
        "can't work",
        "not working",
        "unable to work"
    ]):
        urgency = "High"

    # Medium priority tickets
    elif any(word in ticket_text for word in [
        "problem",
        "issue",
        "error",
        "crash",
        "crashing"
    ]):
        urgency = "Medium"

    # Otherwise Low
    else:
        urgency = "Low"

    # ======================================
    # HUMAN REVIEW
    # ======================================

    # If confidence is below 70%, send to human
    # for manual review.
    human_review = confidence < 0.70

    # ======================================
    # CREATE RESULT
    # ======================================

    result = {
        "ticket_id": ticket_id,
        "subject": subject,
        "category": category,
        "urgency": urgency,
        "confidence": confidence,
        "routing_team": routing_team,
        "human_review": human_review
    }

    return result


# ==========================================
# MAIN PROGRAM
# ==========================================

print()
print("==========================================")
print("       SUPPORT TICKET TRIAGE AGENT")
print("==========================================")
print()


# ==========================================
# READ CSV FILE
# ==========================================

input_file = "data/tickets.csv"

tickets = pd.read_csv(input_file)

print("Tickets loaded successfully!")
print("Total tickets:", len(tickets))
print()


# ==========================================
# PROCESS TICKETS
# ==========================================

results = []

for index, ticket in tickets.iterrows():

    ticket_id = ticket["ticket_id"]
    subject = ticket["subject"]
    description = ticket["description"]

    print("------------------------------------------")
    print("Processing:", ticket_id)
    print("Subject:", subject)

    result = triage_ticket(
        ticket_id,
        subject,
        description
    )

    results.append(result)

    print("Category:", result["category"])
    print("Urgency:", result["urgency"])
    print("Confidence:", result["confidence"])
    print("Routing Team:", result["routing_team"])
    print("Human Review:", result["human_review"])


# ==========================================
# CREATE OUTPUT DATAFRAME
# ==========================================

results_df = pd.DataFrame(results)


# ==========================================
# CREATE OUTPUT FOLDER
# ==========================================

os.makedirs("outputs", exist_ok=True)


# ==========================================
# SAVE RESULTS TO CSV
# ==========================================

output_file = "outputs/results.csv"

results_df.to_csv(
    output_file,
    index=False
)


# ==========================================
# FINAL MESSAGE
# ==========================================

print()
print("==========================================")
print("All tickets processed successfully!")
print("Results saved to:", output_file)
print("==========================================")