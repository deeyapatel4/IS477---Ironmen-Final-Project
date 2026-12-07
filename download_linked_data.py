import requests
import pandas as pd
import time
from pathlib import Path

# API configuration
BASE_URL = "https://api.artic.edu/api/v1"

HEADERS = {
    "User-Agent": "IS477-Student-Research/1.0",
    "Accept": "application/json"
}

# Save new data separately from original data
output_folder = Path("data/linked")
output_folder.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update(HEADERS)


# Function to retrieve API data
def get_data(endpoint, params):
    response = session.get(
        f"{BASE_URL}/{endpoint}",
        params=params,
        timeout=60
    )

    response.raise_for_status()
    time.sleep(0.5)

    return response.json()["data"]


# Function to retrieve specific records by ID
def get_records_by_ids(endpoint, ids):
    records = []
    ids = sorted(set(ids))

    batch_size = 50

    for start in range(0, len(ids), batch_size):
        batch = ids[start:start + batch_size]

        data = get_data(
            endpoint,
            {
                "ids": ",".join(map(str, batch)),
                "limit": batch_size
            }
        )

        records.extend(data)

        print(
            f"{endpoint}: processed "
            f"{min(start + batch_size, len(ids))}"
            f"/{len(ids)} IDs"
        )

    return records


# STEP 1: Collect exhibitions
print("\nCollecting exhibitions...")

exhibitions = []

for page in range(1, 11):
    records = get_data(
        "exhibitions",
        {"limit": 100, "page": page}
    )

    if not records:
        break

    exhibitions.extend(records)

    print(f"Downloaded exhibition page {page}")


# Identify artwork IDs referenced by exhibitions
artwork_ids = set()

for exhibition in exhibitions:
    ids = exhibition.get("artwork_ids") or []
    artwork_ids.update(ids)

print("Exhibition records collected:", len(exhibitions))
print("Unique referenced artwork IDs:", len(artwork_ids))


# STEP 2: Collect related artworks
print("\nCollecting related artworks...")

artworks = get_records_by_ids(
    "artworks",
    artwork_ids
)


# Identify artist IDs referenced by artworks
artist_ids = set()

for artwork in artworks:
    artist_id = artwork.get("artist_id")

    if artist_id is not None:
        artist_ids.add(artist_id)

print("Artwork records collected:", len(artworks))
print("Unique referenced artist IDs:", len(artist_ids))


# STEP 3: Collect related agents
print("\nCollecting related agents...")

agents = get_records_by_ids(
    "agents",
    artist_ids
)


# STEP 4: Save all three datasets
datasets = {
    "exhibitions": exhibitions,
    "artworks": artworks,
    "agents": agents
}

print("\nSaving datasets...")

for name, records in datasets.items():
    df = pd.json_normalize(records)

    filename = output_folder / f"{name}.csv"

    df.to_csv(filename, index=False)

    print(f"Saved {len(df)} records to {filename}")


# STEP 5: Print collection summary
print("\nDATA COLLECTION SUMMARY")
print("-----------------------")
print("Exhibitions:", len(exhibitions))
print("Artworks:", len(artworks))
print("Agents:", len(agents))

print("\nData collection complete.")