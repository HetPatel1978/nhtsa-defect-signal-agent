
import json
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import urlopen

ENDPOINT = "https://data.transportation.gov/resource/6axg-epim.json"
PAGE_SIZE = 250

WHERE = (
    "report_received_date >= '2020-01-01T00:00:00' "
    "AND report_received_date < '2025-01-01T00:00:00' "
    "AND recall_type = 'Vehicle' "
    "AND ("
    "lower(manufacturer) like '%toyota%' "
    "OR lower(manufacturer) like '%honda%'"
    ")"
)

all_recalls = []
offset = 0

while True:
    params = {
        "$where": WHERE,
        "$order": "report_received_date ASC, nhtsa_id ASC",
        "$limit": PAGE_SIZE,
        "$offset": offset
    }

    url = ENDPOINT + "?" + urlencode(params)

    with urlopen(url, timeout=60) as response:
        batch = json.load(response)

    print(f"Offset {offset}: {len(batch)} records")
    all_recalls.extend(batch)

    if len(batch) < PAGE_SIZE:
        break

    offset += PAGE_SIZE

# Verify campaign identifiers
campaign_ids = [
    r["nhtsa_id"] for r in all_recalls
]

assert len(campaign_ids) == len(set(campaign_ids)), (
    "Duplicate campaign IDs detected"
)

# Preserve source records and collection metadata
output = {
    "source": ENDPOINT,
    "filter": WHERE,
    "retrieved_at_utc": datetime.now(
        timezone.utc
    ).isoformat(),
    "total_records": len(all_recalls),
    "recalls": all_recalls
}

with open(
    "recall_candidates_2020_2024.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(output, file, indent=2)

print("\nTotal recall records:", len(all_recalls))
print("Unique campaigns:", len(set(campaign_ids)))
print("Saved: recall_candidates_2020_2024.json")
