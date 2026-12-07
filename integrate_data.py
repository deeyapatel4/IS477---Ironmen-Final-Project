
import pandas as pd
import json
from pathlib import Path

# Input and output folders
input_folder = Path("data/cleaned")
output_folder = Path("data/integrated")
results_folder = Path("results")

output_folder.mkdir(parents=True, exist_ok=True)
results_folder.mkdir(exist_ok=True)

# Load cleaned datasets
artworks = pd.read_csv(input_folder / "artworks.csv")
agents = pd.read_csv(input_folder / "agents.csv")
exhibitions = pd.read_csv(input_folder / "exhibitions.csv")

report = []


def log(message):
    print(message)
    report.append(str(message))


# ==========================================
# STEP 1: PREPARE IDENTIFIERS
# ==========================================

artworks = artworks.rename(columns={
    "id": "artwork_id",
    "title": "artwork_title",
    "artist_id": "primary_artist_id",
    "artist_title": "primary_artist_title",
    "source_updated_at": "artwork_source_updated_at",
    "updated_at": "artwork_updated_at",
    "timestamp": "artwork_timestamp"
})

agents = agents.rename(columns={
    "id": "artist_id",
    "title": "agent_name",
    "source_updated_at": "agent_source_updated_at",
    "updated_at": "agent_updated_at",
    "timestamp": "agent_timestamp"
})

exhibitions = exhibitions.rename(columns={
    "id": "exhibition_id",
    "title": "exhibition_title",
    "source_updated_at": "exhibition_source_updated_at",
    "updated_at": "exhibition_updated_at",
    "timestamp": "exhibition_timestamp"
})

artworks["artwork_id"] = artworks["artwork_id"].astype("Int64")
agents["artist_id"] = agents["artist_id"].astype("Int64")
exhibitions["exhibition_id"] = (
    exhibitions["exhibition_id"].astype("Int64")
)

log("===== DATA INTEGRATION =====")
log(f"Source exhibitions: {len(exhibitions)}")
log(f"Source artworks: {len(artworks)}")
log(f"Source agents: {len(agents)}")


# ==========================================
# STEP 2: EXHIBITION-ARTWORK RELATIONSHIPS
# ==========================================

exhibition_links = exhibitions.copy()

# Convert JSON strings back into lists
exhibition_links["artwork_ids"] = (
    exhibition_links["artwork_ids"].apply(json.loads)
)

# Create one row per artwork reference
exhibition_links = exhibition_links.explode(
    "artwork_ids",
    ignore_index=True
)

# Empty lists do not represent actual relationships
exhibition_links = exhibition_links.dropna(
    subset=["artwork_ids"]
)

exhibition_links = exhibition_links.rename(
    columns={"artwork_ids": "artwork_id"}
)

exhibition_links["artwork_id"] = (
    exhibition_links["artwork_id"].astype("Int64")
)

log("\n===== EXHIBITION-ARTWORK LINKS =====")

log(f"Original artwork references: {len(exhibition_links)}")

# Remove only repeated exhibition-artwork pairs
duplicate_links = exhibition_links.duplicated(
    subset=["exhibition_id", "artwork_id"]
).sum()

exhibition_links = exhibition_links.drop_duplicates(
    subset=["exhibition_id", "artwork_id"]
)

log(f"Duplicate relationships removed: {duplicate_links}")
log(f"Unique exhibition-artwork links: {len(exhibition_links)}")


# ==========================================
# STEP 3: JOIN EXHIBITIONS AND ARTWORKS
# ==========================================

exhibition_artworks = exhibition_links.merge(
    artworks,
    on="artwork_id",
    how="left",
    validate="many_to_one",
    indicator="artwork_match"
)

matched_artworks = exhibition_artworks[
    exhibition_artworks["artwork_match"] == "both"
]

log("\n===== EXHIBITION-ARTWORK INTEGRATION =====")

log(f"Total relationship rows: {len(exhibition_artworks)}")
log(f"Matched artwork relationships: {len(matched_artworks)}")

log(
    "Unmatched artwork relationships: "
    f"{len(exhibition_artworks) - len(matched_artworks)}"
)

log(
    "Unique matched exhibitions: "
    f"{matched_artworks['exhibition_id'].nunique()}"
)

log(
    "Unique matched artworks: "
    f"{matched_artworks['artwork_id'].nunique()}"
)

exhibition_artworks.to_csv(
    output_folder / "exhibition_artworks.csv",
    index=False
)


# ==========================================
# STEP 4: EXPAND ARTIST RELATIONSHIPS
# ==========================================

integrated = exhibition_artworks.copy()


def parse_artist_ids(value):
    if pd.isna(value):
        return []

    return json.loads(value)


integrated["artist_ids"] = (
    integrated["artist_ids"].apply(parse_artist_ids)
)

integrated = integrated.explode(
    "artist_ids",
    ignore_index=True
)

integrated = integrated.rename(
    columns={"artist_ids": "artist_id"}
)

integrated["artist_id"] = (
    integrated["artist_id"].astype("Int64")
)

# Remove only repeated exhibition-artwork-artist links
duplicate_artist_links = integrated.duplicated(
    subset=["exhibition_id", "artwork_id", "artist_id"]
).sum()

integrated = integrated.drop_duplicates(
    subset=["exhibition_id", "artwork_id", "artist_id"]
)

log("\n===== ARTIST RELATIONSHIPS =====")

log(f"Duplicate artist links removed: {duplicate_artist_links}")
log(f"Rows after expanding artist lists: {len(integrated)}")

log(
    "Rows without artist references: "
    f"{integrated['artist_id'].isna().sum()}"
)


# ==========================================
# STEP 5: JOIN AGENT INFORMATION
# ==========================================

integrated = integrated.merge(
    agents,
    on="artist_id",
    how="left",
    validate="many_to_one",
    indicator="agent_match"
)

# Identify records matched across all three datasets
integrated["fully_matched"] = (
    integrated["artwork_match"].eq("both")
    & integrated["agent_match"].eq("both")
)

fully_matched = integrated[
    integrated["fully_matched"]
].copy()

log("\n===== FINAL INTEGRATION RESULTS =====")

log(f"Total integrated rows: {len(integrated)}")
log(f"Fully matched rows: {len(fully_matched)}")

log(
    "Rows with artist IDs but no matching agent: "
    f"{(integrated['artist_id'].notna() & integrated['agent_match'].eq('left_only')).sum()}"
)

log(
    "Unique fully matched exhibitions: "
    f"{fully_matched['exhibition_id'].nunique()}"
)

log(
    "Unique fully matched artworks: "
    f"{fully_matched['artwork_id'].nunique()}"
)

log(
    "Unique fully matched artists: "
    f"{fully_matched['artist_id'].nunique()}"
)

if len(integrated) > 0:
    match_rate = len(fully_matched) / len(integrated) * 100
    log(f"Fully matched row rate: {match_rate:.2f}%")


# ==========================================
# STEP 6: SAVE INTEGRATED DATASETS
# ==========================================

integrated.to_csv(
    output_folder / "integrated_data.csv",
    index=False
)

log("\n===== OUTPUT FILES =====")
log("data/integrated/exhibition_artworks.csv")
log("data/integrated/integrated_data.csv")
log("Data integration complete.")

report_file = results_folder / "integration_results.txt"

report_file.write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

print(f"\nIntegration report saved to {report_file}")
