
from app.data_loader import load_datasets, validate_datasets

# Load all datasets
data = load_datasets()

print("\n========== DATASET SUMMARY ==========")

for name, df in data.items():
    print(f"\n{name.upper()}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

# Validate datasets
report = validate_datasets(data)

print("\n========== DATA QUALITY REPORT ==========")

for name, details in report.items():
    print(f"\n{name.upper()}")

    if name == "reference_checks":
        for check, count in details.items():
            print(f"{check}: {count}")
        continue

    print("Rows:", details["rows"])
    print("Columns:", details["columns"])
    print("Duplicate Rows:", details["duplicate_rows"])
    print("Duplicate Keys:", details["duplicate_keys"])

    print("Missing Values:")
    for column, count in details["missing_values"].items():
        if count > 0:
            print(f"  {column}: {count}")

print("\n========== VALIDATION COMPLETED ==========")
