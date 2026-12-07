
import pandas as pd
import json
from pathlib import Path

results_folder = Path("results")
results_folder.mkdir(exist_ok=True)

# Load integrated datasets
artwork_links = pd.read_csv(
    "data/integrated/exhibition_artworks.csv"
)

integrated = pd.read_csv(
    "data/integrated/integrated_data.csv"
)

# Load cleaned source datasets
artworks = pd.read_csv("data/cleaned/artworks.csv")
agents = pd.read_csv("data/cleaned/agents.csv")
exhibitions = pd.read_csv("data/cleaned/exhibitions.csv")

report = []


def log(message):
    print(message)
    report.append(str(message))


def missing_summary(df, columns):
    for column in columns:
        missing = df[column].isna().sum()
        percentage = missing / len(df) * 100

        log(
            f"{column}: {missing} missing "
            f"({percentage:.2f}%)"
        )


log("===== POST-INTEGRATION QUALITY ASSESSMENT =====")

log(f"Exhibition-artwork rows: {len(artwork_links)}")
log(f"Integrated rows: {len(integrated)}")

matched = integrated[
    integrated["fully_matched"].eq(True)
].copy()


# ==========================================
# STEP 1: COMPLETENESS
# ==========================================

log("\n===== COMPLETENESS =====")

log("\nExhibition-artwork dataset:")

missing_summary(
    artwork_links,
    [
        "exhibition_title",
        "exhibition_year",
        "artwork_title",
        "artwork_category",
        "classification_title",
        "style_title"
    ]
)

log("\nIntegrated artist dataset:")

missing_summary(
    integrated,
    [
        "exhibition_year",
        "artwork_title",
        "artist_id",
        "agent_name",
        "agent_type_title",
        "birth_date",
        "death_date"
    ]
)

log("\nFully matched dataset:")

missing_summary(
    matched,
    [
        "classification_title",
        "style_title",
        "agent_name",
        "birth_date",
        "death_date"
    ]
)

log(
    "\nFully matched rows: "
    f"{len(matched)} of {len(integrated)}"
)

log(
    "Fully matched row rate: "
    f"{len(matched) / len(integrated) * 100:.2f}%"
)

log(
    "Fully matched exhibition coverage: "
    f"{matched['exhibition_id'].nunique() / len(exhibitions) * 100:.2f}%"
)

log(
    "Fully matched artwork coverage: "
    f"{matched['artwork_id'].nunique() / len(artworks) * 100:.2f}%"
)


# ==========================================
# STEP 2: CONSISTENCY
# ==========================================

log("\n===== CONSISTENCY =====")

log(
    "Duplicate exhibition-artwork pairs: "
    f"{artwork_links.duplicated(['exhibition_id', 'artwork_id']).sum()}"
)

log(
    "Duplicate exhibition-artwork-artist relationships: "
    f"{integrated.duplicated(['exhibition_id', 'artwork_id', 'artist_id']).sum()}"
)

log(
    "Missing exhibition identifiers: "
    f"{integrated['exhibition_id'].isna().sum()}"
)

log(
    "Missing artwork identifiers: "
    f"{integrated['artwork_id'].isna().sum()}"
)

log(
    "Unique artwork categories: "
    f"{artwork_links['artwork_category'].nunique()}"
)

log(
    "Unique artwork classifications: "
    f"{artwork_links['classification_title'].nunique()}"
)

log(
    "Unique artwork styles: "
    f"{artwork_links['style_title'].nunique()}"
)

log("\nArtwork category frequencies:")

log(
    artwork_links["artwork_category"]
    .value_counts(dropna=False)
    .to_string()
)


# ==========================================
# STEP 3: ACCURACY AND RELATIONSHIP VALIDITY
# ==========================================

log("\n===== ACCURACY AND RELATIONSHIP VALIDITY =====")

# Construct expected exhibition-artwork relationships
expected_artwork_links = {
    (int(row.id), int(artwork_id))
    for row in exhibitions.itertuples()
    for artwork_id in json.loads(row.artwork_ids)
}

actual_artwork_links = set(
    zip(
        artwork_links["exhibition_id"],
        artwork_links["artwork_id"]
    )
)

log(
    "Unexpected exhibition-artwork relationships: "
    f"{len(actual_artwork_links - expected_artwork_links)}"
)

log(
    "Missing expected exhibition-artwork relationships: "
    f"{len(expected_artwork_links - actual_artwork_links)}"
)

# Construct expected artwork-artist relationships
expected_artist_links = {
    (int(row.id), int(artist_id))
    for row in artworks.itertuples()
    for artist_id in json.loads(row.artist_ids)
}

actual_artist_rows = integrated.dropna(
    subset=["artist_id"]
)

actual_artist_links = set(
    zip(
        actual_artist_rows["artwork_id"],
        actual_artist_rows["artist_id"].astype(int)
    )
)

log(
    "Unexpected artwork-artist relationships: "
    f"{len(actual_artist_links - expected_artist_links)}"
)

log(
    "Missing expected artwork-artist relationships: "
    f"{len(expected_artist_links - actual_artist_links)}"
)

# Verify matched agent identifiers exist in source data
source_agent_ids = set(agents["id"])

log(
    "Matched artist IDs absent from source agents: "
    f"{len(set(matched['artist_id']) - source_agent_ids)}"
)

# Chronological plausibility
log(
    "Artwork start year after end year: "
    f"{(artwork_links['date_start'] > artwork_links['date_end']).sum()}"
)

log(
    "Agent birth year after death year: "
    f"{(matched['birth_date'] > matched['death_date']).sum()}"
)

start = pd.to_datetime(
    artwork_links["aic_start_at"],
    errors="coerce",
    format="mixed"
)

end = pd.to_datetime(
    artwork_links["aic_end_at"],
    errors="coerce",
    format="mixed"
)

log(
    "Exhibition start date after end date: "
    f"{(start > end).sum()}"
)

log(
    "Note: These checks establish internal validity, "
    "not independent real-world accuracy."
)


# ==========================================
# STEP 4: TIMELINESS
# ==========================================

log("\n===== TIMELINESS =====")

timestamp_columns = [
    "exhibition_source_updated_at",
    "exhibition_updated_at",
    "exhibition_timestamp",
    "artwork_source_updated_at",
    "artwork_updated_at",
    "artwork_timestamp",
    "agent_source_updated_at",
    "agent_updated_at",
    "agent_timestamp"
]

for column in timestamp_columns:
    dates = pd.to_datetime(
        matched[column],
        errors="coerce",
        format="mixed",
        utc=True
    )

    log(f"\n{column}")
    log(f"Earliest: {dates.min()}")
    log(f"Latest: {dates.max()}")
    log(f"Missing or invalid: {dates.isna().sum()}")

future = artwork_links[
    artwork_links["is_future_exhibition"].eq(True)
]

log(
    "\nFuture-dated exhibitions in integrated data: "
    f"{future['exhibition_id'].nunique()}"
)

log(
    "Exhibitions with missing start dates in integrated data: "
    f"{artwork_links.loc[artwork_links['exhibition_year'].isna(), 'exhibition_id'].nunique()}"
)


# ==========================================
# STEP 5: INVESTIGATE UNMATCHED ARTISTS
# ==========================================

log("\n===== UNMATCHED ARTIST INVESTIGATION =====")

unmatched = integrated[
    integrated["artist_id"].notna()
    & integrated["agent_match"].eq("left_only")
].copy()

missing_artist_ids = sorted(
    unmatched["artist_id"].astype(int).unique()
)

log(f"Unmatched artist relationship rows: {len(unmatched)}")

log(
    "Unique unmatched artist IDs: "
    f"{len(missing_artist_ids)}"
)

log(
    "Unique artworks affected: "
    f"{unmatched['artwork_id'].nunique()}"
)

log(
    "Unique exhibitions affected: "
    f"{unmatched['exhibition_id'].nunique()}"
)

pd.DataFrame({
    "artist_id": missing_artist_ids
}).to_csv(
    results_folder / "missing_artist_ids.csv",
    index=False
)

log("\nMissing artist IDs:")
log(missing_artist_ids)


# ==========================================
# STEP 6: HISTORICAL ANALYSIS ELIGIBILITY
# ==========================================

log("\n===== HISTORICAL ANALYSIS ELIGIBILITY =====")

historical_artworks = artwork_links[
    artwork_links["artwork_match"].eq("both")
    & artwork_links["is_future_exhibition"].eq(False)
    & artwork_links["exhibition_year"].notna()
]

historical_artists = matched[
    matched["is_future_exhibition"].eq(False)
    & matched["exhibition_year"].notna()
]

individual_artists = historical_artists[
    historical_artists["is_individual"].eq(True)
    & historical_artists["birth_date"].notna()
]

log(
    "Eligible historical exhibition-artwork rows: "
    f"{len(historical_artworks)}"
)

log(
    "Eligible historical exhibitions: "
    f"{historical_artworks['exhibition_id'].nunique()}"
)

log(
    "Eligible historical artist relationship rows: "
    f"{len(historical_artists)}"
)

log(
    "Unique individual artists with known birth years: "
    f"{individual_artists['artist_id'].nunique()}"
)


# ==========================================
# STEP 7: SAVE REPORT
# ==========================================

log("\nPost-integration quality assessment complete.")

report_file = results_folder / "post_integration_quality.txt"

report_file.write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

print(f"\nReport saved to {report_file}")

