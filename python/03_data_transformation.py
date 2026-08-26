import pandas as pd
from pathlib import Path

OUTPUT_DIR = Path("../output")

# -------------------------
# CLIENT TRANSFORMATION
# -------------------------

clients = pd.read_csv(
    OUTPUT_DIR / "clients_cleaned.csv"
)

status_mapping = {
    "Active": "ACTIVE",
    "Inactive": "INACTIVE",
    "Closed": "CLOSED"
}

clients["Status"] = clients["Status"].map(
    status_mapping
)

clients.to_csv(
    OUTPUT_DIR / "clients_migration_ready.csv",
    index=False
)


# -------------------------
# CONTACT TRANSFORMATION
# -------------------------

contacts = pd.read_csv(
    OUTPUT_DIR / "contacts_cleaned.csv"
)

contacts["Full_Name"] = (
    contacts["First_Name"] + " " +
    contacts["Last_Name"]
).str.strip()

contacts.to_csv(
    OUTPUT_DIR / "contacts_migration_ready.csv",
    index=False
)


# -------------------------
# MATTER TRANSFORMATION
# -------------------------

matters = pd.read_csv(
    OUTPUT_DIR / "matters_cleaned.csv"
)

matters["Status"] = matters["Status"].str.upper()

matters.to_csv(
    OUTPUT_DIR / "matters_migration_ready.csv",
    index=False
)


# -------------------------
# TRANSACTION TRANSFORMATION
# -------------------------

transactions = pd.read_csv(
    OUTPUT_DIR / "transactions_cleaned.csv"
)

transactions["Amount"] = transactions["Amount"].round(2)

transactions.to_csv(
    OUTPUT_DIR / "transactions_migration_ready.csv",
    index=False
)

print("Data transformation completed.")
