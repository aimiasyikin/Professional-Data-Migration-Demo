import pandas as pd
from pathlib import Path

OUTPUT_DIR = Path("../output")

validation_results = []


def add_result(dataset, rule, status, issue_count):
    validation_results.append({
        "Dataset": dataset,
        "Validation_Rule": rule,
        "Status": status,
        "Issue_Count": issue_count
    })


# -------------------------
# CLIENT VALIDATION
# -------------------------

clients = pd.read_csv(
    OUTPUT_DIR / "clients_migration_ready.csv"
)

duplicate_clients = clients["Client_ID"].duplicated().sum()

add_result(
    "Clients",
    "Client ID must be unique",
    "PASS" if duplicate_clients == 0 else "FAIL",
    duplicate_clients
)


missing_client_names = clients["Client_Name"].isna().sum()

add_result(
    "Clients",
    "Client Name is required",
    "PASS" if missing_client_names == 0 else "FAIL",
    missing_client_names
)


# -------------------------
# CONTACT VALIDATION
# -------------------------

contacts = pd.read_csv(
    OUTPUT_DIR / "contacts_migration_ready.csv"
)

valid_client_ids = set(clients["Client_ID"])

invalid_contacts = (
    ~contacts["Client_ID"].isin(valid_client_ids)
).sum()

add_result(
    "Contacts",
    "Client ID must exist in Clients",
    "PASS" if invalid_contacts == 0 else "FAIL",
    invalid_contacts
)


# -------------------------
# MATTER VALIDATION
# -------------------------

matters = pd.read_csv(
    OUTPUT_DIR / "matters_migration_ready.csv"
)

invalid_matters = (
    ~matters["Client_ID"].isin(valid_client_ids)
).sum()

add_result(
    "Matters",
    "Client ID must exist in Clients",
    "PASS" if invalid_matters == 0 else "FAIL",
    invalid_matters
)


# -------------------------
# TRANSACTION VALIDATION
# -------------------------

transactions = pd.read_csv(
    OUTPUT_DIR / "transactions_migration_ready.csv"
)

valid_matter_ids = set(matters["Matter_ID"])

invalid_transactions = (
    ~transactions["Matter_ID"].isin(valid_matter_ids)
).sum()

add_result(
    "Transactions",
    "Matter ID must exist in Matters",
    "PASS" if invalid_transactions == 0 else "FAIL",
    invalid_transactions
)


negative_amounts = (
    transactions["Amount"] < 0
).sum()

add_result(
    "Transactions",
    "Transaction amount must not be negative",
    "PASS" if negative_amounts == 0 else "FAIL",
    negative_amounts
)


# -------------------------
# SAVE REPORT
# -------------------------

report = pd.DataFrame(validation_results)

report.to_csv(
    OUTPUT_DIR / "validation_report.csv",
    index=False
)

print("\nVALIDATION REPORT")
print("=" * 60)
print(report.to_string(index=False))

print("\nValidation completed.")
