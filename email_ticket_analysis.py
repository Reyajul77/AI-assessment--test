import pandas as pd

# Load CSV file (replace with actual file path if running locally)
file_path = "emails.csv"
df = pd.read_csv(file_path)

# Define categories based on keywords
categories = {
    "Login/Access Issue": ["log in", "login", "password", "reset", "system access"],
    "Billing/Subscription Issue": ["billing", "charged", "refund", "subscription", "pricing tier"],
    "Account Verification": ["verification", "verify", "account"],
    "Downtime/System Issue": ["server", "down", "inaccessible", "downtime"],
    "Product/API Query": ["api", "integration", "crm", "product pricing"]
}

# Function to categorize a ticket
def categorize_ticket(text):
    text = str(text).lower()
    for category, keywords in categories.items():
        if any(keyword in text for keyword in keywords):
            return category
    return "Other"

# Apply categorization based on subject + body
df["category"] = (df["subject"] + " " + df["body"]).apply(categorize_ticket)

# Flag urgent tickets
df["priority"] = df["subject"].str.lower().apply(
    lambda x: "High" if any(word in str(x) for word in ["urgent", "immediate", "critical"]) else "Normal"
)

# Summary reports
category_counts = df["category"].value_counts()
sender_counts = df["sender"].value_counts()
urgent_tickets = df[df["priority"] == "High"]

print("=== Ticket Counts by Category ===")
print(category_counts)

print("\n=== Ticket Counts by Sender ===")
print(sender_counts)

print("\n=== Urgent Tickets ===")
print(urgent_tickets[["sender", "subject", "sent_date"]])
