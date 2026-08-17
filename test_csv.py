import pandas as pd

# Read the CSV file
tickets = pd.read_csv("data/tickets.csv")

# Display all tickets
print("\n===== SUPPORT TICKETS =====\n")

print(tickets.to_string(index=False))