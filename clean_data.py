
import pandas as pd
import ast
import json
from pathlib import Path

# Input and output folders
input_folder = Path("data/linked")
output_folder = Path("data/cleaned")
results_folder = Path("results")

output_folder.mkdir(parents=True, exist_ok=True)
results_folder.mkdir(exist_ok=True)

# Fixed collection date for reproducibility
collection_date = pd.Timestamp("2026-12-07").date()


# Load raw datasets
artworks = pd.read_csv(input_folder / "artworks.csv")
exhibitions = pd.read_csv(input_folder / "exhibitions.csv")

# Load original and supplemental agent records
original_agents = pd.read_csv(input_folder / "agents.csv")

supplemental_agents = pd.read_csv(
    "data/supplemental/agents.csv"
)

# Verify that agent identifiers do not overlap
assert original_agents["id"].is_unique
assert supplemental_agents["id"].is_unique
assert original_agents["id"].notna().all()
assert supplemental_agents["id"].notna().all()

assert not set(original_agents["id"]).intersection(
    set(supplemental_agents["id"])
)

# Combine original and supplemental agents
agents = pd.concat(
    [original_agents, supplemental_agents],
    ignore_index=True
)

assert agents["id"].is_unique

assert len(agents) == (
    len(original_agents) + len(supplemental_agents)
)


report = []


def log(message):
    print(message)
    report.append(str(message))


# Standardize serialized ID lists
def parse_ids(value):
    if pd.isna(value):
        return []

    parsed = ast.literal_eval(value)

    if not isinstance(parsed, list):
        raise ValueError(f"Invalid ID list: {value}")

    return [int(item) for item in parsed]


# Standardize numeric identifiers
def clean_id(series):
    return pd.to_numeric(
        series, errors="raise"
    ).astype("Int64")


# Standardize text while preserving missing values
def clean_text(series):
    return series.astype("string").str.strip().replace("", pd.NA)


# ==========================================
# STEP 1: CLEAN ARTWORKS
# ==========================================

log("===== ARTWORK CLEANING =====")
log(f"Original rows: {len(artworks)}")

artwork_columns = [
    "id",
    "title",
    "artist_id",
    "artist_title",
    "artist_ids",
    "date_start",
    "date_end",
    "date_display",
    "artwork_type_title",
    "classification_title",
    "style_title",
    "department_title",
    "place_of_origin",
    "source_updated_at",
    "updated_at",
    "timestamp"
]

artworks = artworks[artwork_columns].copy()

artworks["id"] = clean_id(artworks["id"])
artworks["artist_id"] = clean_id(artworks["artist_id"])

text_columns = [
    "title",
    "artist_title",
    "date_display",
    "artwork_type_title",
    "classification_title",
    "style_title",
    "department_title",
    "place_of_origin"
]

for column in text_columns:
    artworks[column] = clean_text(artworks[column])

# Use museum artwork types as broad categories
artworks["artwork_category"] = (
    artworks["artwork_type_title"].fillna("Unknown")
)

# Preserve all artist relationships
artist_lists = artworks["artist_ids"].apply(parse_ids)

artworks["artist_count"] = artist_lists.apply(len)

artworks["has_artist_reference"] = (
    artworks["artist_count"] > 0
)

artworks["artist_ids"] = artist_lists.apply(json.dumps)

# Standardize artwork creation years
for column in ["date_start", "date_end"]:
    artworks[column] = pd.to_numeric(
        artworks[column], errors="raise"
    ).astype("Int64")

# Check identifiers
assert artworks["id"].notna().all()
assert artworks["id"].is_unique

log(f"Cleaned rows: {len(artworks)}")
log(f"Cleaned columns: {len(artworks.columns)}")

log(
    "Missing classifications: "
    f"{artworks['classification_title'].isna().sum()}"
)

log(
    "Missing styles: "
    f"{artworks['style_title'].isna().sum()}"
)

log(
    "Unknown artwork categories: "
    f"{artworks['artwork_category'].eq('Unknown').sum()}"
)

log(
    "Artworks with multiple artists: "
    f"{artworks['artist_count'].gt(1).sum()}"
)

log(
    "Artworks without artist references: "
    f"{artworks['artist_count'].eq(0).sum()}"
)

artworks.to_csv(
    output_folder / "artworks.csv",
    index=False
)


# ==========================================
# STEP 2: CLEAN AGENTS
# ==========================================

log("\n===== AGENT CLEANING =====")

log(f"Original agent records: {len(original_agents)}")
log(f"Supplemental agent records: {len(supplemental_agents)}")
log(f"Combined agent records: {len(agents)}")

agent_columns = [
    "id",
    "title",
    "is_artist",
    "agent_type_title",
    "birth_date",
    "death_date",
    "source_updated_at",
    "updated_at",
    "timestamp"
]

agents = agents[agent_columns].copy()

agents["id"] = clean_id(agents["id"])
agents["title"] = clean_text(agents["title"])

agents["agent_type_title"] = clean_text(
    agents["agent_type_title"]
)

# Preserve missing years
for column in ["birth_date", "death_date"]:
    agents[column] = pd.to_numeric(
        agents[column], errors="raise"
    ).astype("Int64")

# Identify individual artists
agents["is_individual"] = (
    agents["agent_type_title"]
    .eq("Individual")
    .fillna(False)
)

assert agents["id"].notna().all()
assert agents["id"].is_unique

log(f"Cleaned rows: {len(agents)}")
log(f"Cleaned columns: {len(agents.columns)}")

log(
    "Individual agents: "
    f"{agents['is_individual'].sum()}"
)

log(
    "Missing birth years: "
    f"{agents['birth_date'].isna().sum()}"
)

log(
    "Missing death years: "
    f"{agents['death_date'].isna().sum()}"
)

agents.to_csv(
    output_folder / "agents.csv",
    index=False
)


# ==========================================
# STEP 3: CLEAN EXHIBITIONS
# ==========================================

log("\n===== EXHIBITION CLEANING =====")
log(f"Original rows: {len(exhibitions)}")

exhibition_columns = [
    "id",
    "title",
    "aic_start_at",
    "aic_end_at",
    "status",
    "artwork_ids",
    "source_updated_at",
    "updated_at",
    "timestamp"
]

exhibitions = exhibitions[exhibition_columns].copy()

exhibitions["id"] = clean_id(exhibitions["id"])
exhibitions["title"] = clean_text(exhibitions["title"])
exhibitions["status"] = clean_text(exhibitions["status"])

# Preserve original exhibition dates
exhibitions["original_start_at"] = exhibitions["aic_start_at"]
exhibitions["original_end_at"] = exhibitions["aic_end_at"]

# Standardize exhibition dates
start_dates = pd.to_datetime(
    exhibitions["aic_start_at"],
    errors="coerce",
    utc=True
)

end_dates = pd.to_datetime(
    exhibitions["aic_end_at"],
    errors="coerce",
    utc=True
)

# Convert to Chicago local dates
start_dates = start_dates.dt.tz_convert("America/Chicago")
end_dates = end_dates.dt.tz_convert("America/Chicago")

exhibitions["aic_start_at"] = start_dates.dt.strftime("%Y-%m-%d")
exhibitions["aic_end_at"] = end_dates.dt.strftime("%Y-%m-%d")

exhibitions["exhibition_year"] = (
    start_dates.dt.year.astype("Int64")
)

exhibitions["exhibition_decade"] = (
    exhibitions["exhibition_year"] // 10 * 10
)

exhibitions["missing_start_date"] = start_dates.isna()

# Flag future exhibitions
exhibitions["is_future_exhibition"] = (
    start_dates.dt.date.apply(
        lambda value: (
            pd.notna(value) and value > collection_date
        )
    )
)

# Standardize artwork reference lists
artwork_lists = exhibitions["artwork_ids"].apply(parse_ids)

exhibitions["artwork_count"] = artwork_lists.apply(len)

exhibitions["has_artwork_reference"] = (
    exhibitions["artwork_count"] > 0
)

exhibitions["artwork_ids"] = artwork_lists.apply(json.dumps)

assert exhibitions["id"].notna().all()
assert exhibitions["id"].is_unique

log(f"Cleaned rows: {len(exhibitions)}")
log(f"Cleaned columns: {len(exhibitions.columns)}")

log(
    "Missing or invalid start dates: "
    f"{exhibitions['missing_start_date'].sum()}"
)

log(
    "Future exhibitions: "
    f"{exhibitions['is_future_exhibition'].sum()}"
)

log(
    "Exhibitions without artwork references: "
    f"{exhibitions['artwork_count'].eq(0).sum()}"
)

log(
    "Exhibitions with artwork references: "
    f"{exhibitions['has_artwork_reference'].sum()}"
)

exhibitions.to_csv(
    output_folder / "exhibitions.csv",
    index=False
)


# ==========================================
# STEP 4: SAVE CLEANING REPORT
# ==========================================

log("\n===== CLEANING SUMMARY =====")

log(f"Final artwork records: {len(artworks)}")
log(f"Final agent records: {len(agents)}")
log(f"Final exhibition records: {len(exhibitions)}")

log("Original datasets preserved.")
log("No source records removed.")
log("Cleaned datasets saved to data/cleaned/")
log("Data cleaning complete.")

report_file = results_folder / "cleaning_results.txt"

report_file.write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

print(f"\nCleaning report saved to {report_file}")

