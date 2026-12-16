
import json
import hashlib
from pathlib import Path
from collections import Counter
from datetime import datetime

file_path = Path("recall_candidates_2020_2024.json")

# Load the saved API response
with file_path.open("r", encoding="utf-8") as f:
    data = json.load(f)

recalls = data["recalls"]

# Verify collection metadata
assert len(recalls) == data["total_records"]

# Check recall identifiers
ids = [r.get("nhtsa_id") for r in recalls]
missing_ids = sum(not x for x in ids)
duplicate_ids = len(ids) - len(set(ids))

# Check important fields
required = [
    "nhtsa_id",
    "report_received_date",
    "manufacturer",
    "component",
    "defect_summary"
]

for field in required:
    missing = sum(
        not r.get(field) for r in recalls
    )
    print(f"Missing {field}: {missing}")

# Check report dates
dates = []
invalid_dates = 0
outside_period = 0

for r in recalls:
    try:
        date = datetime.fromisoformat(
            r["report_received_date"]
        ).date()
        dates.append(date)

        if not (2020 <= date.year <= 2024):
            outside_period += 1

    except (ValueError, TypeError, KeyError):
        invalid_dates += 1

# Manufacturer distribution
manufacturers = Counter(
    r.get("manufacturer", "UNKNOWN")
    for r in recalls
)

print("\n--- Validation Summary ---")
print("Total recalls:", len(recalls))
print("Missing campaign IDs:", missing_ids)
print("Duplicate campaign IDs:", duplicate_ids)
print("Invalid dates:", invalid_dates)
print("Outside 2020-2024:", outside_period)
print("Earliest recall:", min(dates) if dates else None)
print("Latest recall:", max(dates) if dates else None)

print("\nManufacturers:")
for manufacturer, count in manufacturers.most_common():
    print(manufacturer, ":", count)

# Calculate a checksum for reproducibility
checksum = hashlib.sha256(
    file_path.read_bytes()
).hexdigest()

print("\nSHA-256:", checksum)
