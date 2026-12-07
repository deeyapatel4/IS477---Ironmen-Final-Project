
import requests
import pandas as pd
import time
from pathlib import Path

BASE_URL = "https://api.artic.edu/api/v1"

HEADERS = {
    "User-Agent": "IS477-Student-Research/1.0",
    "Accept": "application/json"
}

output_folder = Path("data/supplemental")
output_folder.mkdir(parents=True, exist_ok=True)

results_folder = Path("results")
results_folder.mkdir(exist_ok=True)

# Load missing artist IDs identified during integration
missing = pd.read_csv("results/missing_artist_ids.csv")

artist_ids = sorted(
    set(missing["artist_id"].astype(int))
)

# Load original agents to prevent duplicate acquisition
original_agents = pd.read_csv("data/linked/agents.csv")

existing_ids = set(original_agents["id"].astype(int))

artist_ids = [
    artist_id
    for artist_id in artist_ids
    if artist_id not in existing_ids
]

session = requests.Session()
session.headers.update(HEADERS)

records = []
report = []


def log(message):
    print(message)
    report.append(str(message))


log("===== SUPPLEMENTAL AGENT ACQUISITION =====")

log(f"Original agents: {len(original_agents)}")
log(f"Missing agent IDs requested: {len(artist_ids)}")

# Retrieve missing agents in batches
batch_size = 50

for start in range(0, len(artist_ids), batch_size):

    batch = artist_ids[start:start + batch_size]

    response = session.get(
        f"{BASE_URL}/agents",
        params={
            "ids": ",".join(map(str, batch)),
            "limit": batch_size
        },
        timeout=60
    )

    response.raise_for_status()

    data = response.json()["data"]

    records.extend(data)

    log(
        f"Requested {len(batch)} IDs; "
        f"received {len(data)} records"
    )

    time.sleep(0.5)

# Convert API records into a dataframe
if records:
    supplemental = pd.json_normalize(records)

    supplemental = supplemental.drop_duplicates(
        subset=["id"]
    )

    supplemental = supplemental[
        supplemental["id"].isin(artist_ids)
    ].copy()

else:
    supplemental = pd.DataFrame(
        columns=original_agents.columns
    )

# Verify retrieved IDs
retrieved_ids = set(
    supplemental["id"].astype(int)
)

unresolved_ids = sorted(
    set(artist_ids) - retrieved_ids
)

assert not retrieved_ids.intersection(existing_ids)

# Save supplemental records separately
supplemental.to_csv(
    output_folder / "agents.csv",
    index=False
)

# Document requested IDs
pd.DataFrame({
    "artist_id": artist_ids
}).to_csv(
    output_folder / "requested_artist_ids.csv",
    index=False
)

# Document unresolved IDs
pd.DataFrame({
    "artist_id": unresolved_ids
}).to_csv(
    results_folder / "unresolved_artist_ids.csv",
    index=False
)

log("\n===== ACQUISITION RESULTS =====")

log(f"Requested agents: {len(artist_ids)}")
log(f"Successfully retrieved: {len(supplemental)}")
log(f"Unresolved IDs: {len(unresolved_ids)}")

log(
    "Potential combined agents: "
    f"{len(original_agents) + len(supplemental)}"
)

if artist_ids:
    log(
        "Recovery rate: "
        f"{len(retrieved_ids) / len(artist_ids) * 100:.2f}%"
    )

log(f"Unresolved artist IDs: {unresolved_ids}")

log("\nOriginal datasets preserved.")
log("Supplemental data saved to data/supplemental/")
log("Supplemental acquisition complete.")

report_file = results_folder / "supplemental_acquisition.txt"

report_file.write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)
