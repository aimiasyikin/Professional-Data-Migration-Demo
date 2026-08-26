import pandas as pd
from pathlib import Path

DATA_DIR = Path("../data")

files = [
    "clients_raw.csv",
    "contacts_raw.csv",
    "matters_raw.csv",
    "transactions_raw.csv"
]

print("=" * 60)
print("DATA PROFILING REPORT")
print("=" * 60)

for file in files:

    file_path = DATA_DIR / file
    df = pd.read_csv(file_path)

    print(f"\nDataset: {file}")
    print("-" * 60)

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    print("\nData types:")
    print(df.dtypes)

    print("\nUnique values:")
    for column in df.columns:
        print(f"{column}: {df[column].nunique()}")

print("\nProfiling completed.")
