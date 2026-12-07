
import pandas as pd
import requests
import ast
import json
import time
from pathlib import Path
from datetime import datetime, timezone

BASE_URL = "https://api.artic.edu/api/v1"

HEADERS = {
    "User-Agent": "IS477-Student-Research/1.0",
    "Accept": "application/json"
}

results_folder = Path("results")
results_folder.mkdir(exist_ok=True)

session = requests.Session()
session.headers.update(HEADERS)

datasets = [
    {
        "name": "Artworks",
        "path": "data/linked/artworks.csv",
        "endpoint": "artworks",
        "fields": [
            "id", "title", "artist_id",
            "artist_ids", "date_start", "date_end",
            "artwork_type_title"
        ]
    },
    {
        "name": "Original agents",
        "path": "data/linked/agents.csv",
        "endpoint": "agents",
        "fields": [
            "id", "title", "birth_date",
            "death_date", "agent_type_title"
        ]
    },
    {
        "name": "Supplemental agents",
        "path": "data/supplemental/agents.csv",
        "endpoint": "agents",
        "fields": [
            "id", "title", "birth_date",
            "death_date", "agent_type_title"
        ]
    },
    {
        "name": "Exhibitions",
        "path": "data/linked/exhibitions.csv",
        "endpoint": "exhibitions",
        "fields": [
            "id", "title", "aic_start_at",
            "aic_end_at", "artwork_ids"
        ]
    }
]

comparisons = []
source_records = []
errors = []
report = []

verification_time = datetime.now(
    timezone.utc
).isoformat()


def log(message):
    print(message)
    report.append(str(message))


def normalize(value, field):
    if isinstance(value, list):
        return sorted(value)

    if value is None or pd.isna(value):
        return None

    if field in ["artist_ids", "artwork_ids"]:
        return sorted(ast.literal_eval(str(value)))

    if field in [
        "id", "artist_id", "birth_date",
        "death_date", "date_start", "date_end"
    ]:
        return int(value)

    return str(value).strip()


log("===== SOURCE ACCURACY VERIFICATION =====")
log(f"Verification time: {verification_time}")
log("Sample size: 5 records per input dataset")
log("Sampling random seed: 477")

for dataset in datasets:

    df = pd.read_csv(dataset["path"])

    sample = df.sample(
        n=min(5, len(df)),
        random_state=477
    )

    log(f"\n===== {dataset['name']} =====")

    for _, row in sample.iterrows():

        record_id = int(row["id"])

        url = (
            f"{BASE_URL}/"
            f"{dataset['endpoint']}/{record_id}"
        )

        try:
            response = session.get(
                url,
                timeout=60
            )

            response.raise_for_status()

            source = response.json()["data"]

        except (requests.RequestException, ValueError, KeyError) as error:

            errors.append({
                "dataset": dataset["name"],
                "record_id": record_id,
                "source_url": url,
                "error": str(error)
            })

            log(f"Record {record_id}: request failed")

            time.sleep(0.5)
            continue

        source_records.append({
            "dataset": dataset["name"],
            "record_id": record_id,
            "source_url": url,
            "verified_at": verification_time,
            "fields": {
                field: source[field]
                for field in dataset["fields"]
                if field in source
            }
        })

        record_matches = 0
        checked_fields = 0

        for field in dataset["fields"]:

            if field not in source or field not in row.index:
                comparisons.append({
                    "dataset": dataset["name"],
                    "record_id": record_id,
                    "field": field,
                    "local_value": None,
                    "source_value": None,
                    "match": None,
                    "source_url": url
                })
                continue

            local_value = normalize(row[field], field)

            source_value = normalize(
                source[field], field
            )

            match = local_value == source_value

            checked_fields += 1
            record_matches += int(match)

            comparisons.append({
                "dataset": dataset["name"],
                "record_id": record_id,
                "field": field,
                "local_value": local_value,
                "source_value": source_value,
                "match": match,
                "source_url": url
            })

        log(
            f"Record {record_id}: "
            f"{record_matches}/{checked_fields} "
            "available fields matched"
        )

        time.sleep(0.5)

# Save detailed comparison results
comparison_df = pd.DataFrame(
    comparisons,
    columns=[
        "dataset", "record_id", "field",
        "local_value", "source_value",
        "match", "source_url"
    ]
)

comparison_df.to_csv(
    results_folder / "accuracy_comparisons.csv",
    index=False
)

pd.DataFrame(
    errors,
    columns=[
        "dataset", "record_id",
        "source_url", "error"
    ]
).to_csv(
    results_folder / "accuracy_request_errors.csv",
    index=False
)

# Preserve the source evidence used for verification
with open(
    results_folder / "accuracy_source_records.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        source_records,
        file,
        indent=2,
        ensure_ascii=False
    )

# Calculate verification statistics
total_fields = len(comparison_df)

matched_fields = int(
    comparison_df["match"].eq(True).sum()
)

mismatched_fields = int(
    comparison_df["match"].eq(False).sum()
)

unavailable_fields = int(
    comparison_df["match"].isna().sum()
)

checked_fields = matched_fields + mismatched_fields

log("\n===== VERIFICATION SUMMARY =====")

log("Records requested: 20")
log(f"Records retrieved: {len(source_records)}")
log(f"Failed requests: {len(errors)}")
log(f"Total field comparisons: {total_fields}")
log(f"Available fields checked: {checked_fields}")
log(f"Matched fields: {matched_fields}")
log(f"Mismatched fields: {mismatched_fields}")
log(f"Unavailable fields: {unavailable_fields}")

if checked_fields:
    log(
        "Field agreement rate: "
        f"{matched_fields / checked_fields * 100:.2f}%"
    )

log(
    "\nThis assessment measures agreement with "
    "the museum API at verification time."
)

log(
    "It does not independently establish the "
    "historical accuracy of museum records."
)

log("Original datasets were not modified.")

(results_folder / "accuracy_verification.txt").write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

print("\nSource accuracy verification complete.")
