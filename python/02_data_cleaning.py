import pandas as pd
from pathlib import Path

DATA_DIR = Path("../data")
OUTPUT_DIR = Path("../output")

OUTPUT_DIR.mkdir(exist_ok=True)

# -------------------------
# CLIENTS
# -------------------------

clients = pd.read_csv(DATA_DIR / "clients_raw.csv")

clients["Client_Name"] = clients["Client_Name"].str.strip()
clients["Email"] = clients["Email"].str.strip().str.lower()
clients["Phone"] = clients["Phone"].str.replace(
    r"[^0-9]",
    "",
    regex=True
)

clients["Status"] = clients["Status"].str.strip().str.title()

clients = clients.drop_duplicates(
    subset=["Client_ID"],
    keep="first"
)

clients.to_csv(
    OUTPUT_DIR / "clients_cleaned.csv",
    index=False
)


# -------------------------
# CONTACTS
# -------------------------

contacts = pd.read_csv(DATA_DIR / "contacts_raw.csv")

for column in ["First_Name", "Last_Name", "Email"]:
    contacts[column] = contacts[column].fillna("").str.strip()

contacts["Email"] = contacts["Email"].str.lower()

contacts["Phone"] = contacts["Phone"].str.replace(
    r"[^0-9]",
    "",
    regex=True
)

contacts.to_csv(
    OUTPUT_DIR / "contacts_cleaned.csv",
    index=False
)


# -------------------------
# MATTERS
# -------------------------

matters = pd.read_csv(DATA_DIR / "matters_raw.csv")

matters["Matter_Type"] = (
    matters["Matter_Type"]
    .str.strip()
    .str.title()
)

matters["Status"] = (
    matters["Status"]
    .str.strip()
    .str.title()
)

matters["Open_Date"] = pd.to_datetime(
    matters["Open_Date"],
    dayfirst=True,
    errors="coerce"
)

matters["Open_Date"] = (
    matters["Open_Date"]
    .dt.strftime("%Y-%m-%d")
)

matters.to_csv(
    OUTPUT_DIR / "matters_cleaned.csv",
    index=False
)


# -------------------------
# TRANSACTIONS
# -------------------------

transactions = pd.read_csv(
    DATA_DIR / "transactions_raw.csv"
)

transactions["Transaction_Date"] = pd.to_datetime(
    transactions["Transaction_Date"],
    dayfirst=True,
    errors="coerce"
)

transactions["Transaction_Date"] = (
    transactions["Transaction_Date"]
    .dt.strftime("%Y-%m-%d")
)

transactions["Transaction_Type"] = (
    transactions["Transaction_Type"]
    .str.strip()
    .str.title()
)

transactions["Amount"] = pd.to_numeric(
    transactions["Amount"],
    errors="coerce"
)

transactions = transactions.drop_duplicates(
    subset=["Transaction_ID"],
    keep="first"
)

transactions.to_csv(
    OUTPUT_DIR / "transactions_cleaned.csv",
    index=False
)

print("Data cleaning completed.")
