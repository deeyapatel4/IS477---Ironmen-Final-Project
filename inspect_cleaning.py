import pandas as pd
import ast

# Load the expanded datasets
artworks = pd.read_csv("data/linked/artworks.csv")
agents = pd.read_csv("data/linked/agents.csv")
exhibitions = pd.read_csv("data/linked/exhibitions.csv")


# Inspect artwork categories
print("===== ARTWORK CLASSIFICATIONS =====")

print("Unique classifications:",
      artworks["classification_title"].nunique())

print("\nClassification frequencies:")
print(artworks["classification_title"]
      .value_counts(dropna=False).to_string())


print("\n===== ARTWORK STYLES =====")

print("Unique styles:",
      artworks["style_title"].nunique())

print("\nTop 30 styles:")
print(artworks["style_title"]
      .value_counts(dropna=False).head(30))


# Inspect artwork types
print("\n===== ARTWORK TYPES =====")

print(artworks["artwork_type_title"]
      .value_counts(dropna=False).to_string())


# Check for differences in capitalization and whitespace
print("\n===== CLASSIFICATION LABEL CONSISTENCY =====")

labels = artworks["classification_title"].dropna()

normalized = labels.str.strip().str.casefold()

comparison = pd.DataFrame({
    "original": labels,
    "normalized": normalized
}).drop_duplicates()

variants = comparison[
    comparison.duplicated("normalized", keep=False)
]

print(variants.sort_values("normalized").to_string(index=False))

print("\nLabels with leading or trailing whitespace:",
      (labels != labels.str.strip()).sum())


# Inspect agent types
print("\n===== AGENT TYPES =====")

print(agents["agent_type_title"]
      .value_counts(dropna=False).to_string())

print("\nIs artist:")
print(agents["is_artist"].value_counts(dropna=False))


# Inspect exhibition dates
print("\n===== EXHIBITION DATE COVERAGE =====")

start_dates = pd.to_datetime(
    exhibitions["aic_start_at"],
    errors="coerce",
    utc=True
)

print("Earliest exhibition:", start_dates.min())
print("Latest exhibition:", start_dates.max())

print("\nExhibitions by decade:")

decades = (start_dates.dt.year // 10) * 10

print(decades.value_counts(dropna=False).sort_index())


# Inspect exhibition artwork references
print("\n===== EXHIBITION ARTWORK REFERENCES =====")


def parse_ids(value):
    if pd.isna(value):
        return []

    parsed = ast.literal_eval(value)

    if not isinstance(parsed, list):
        raise ValueError(f"Unexpected artwork IDs: {value}")

    return parsed


artwork_lists = exhibitions["artwork_ids"].apply(parse_ids)

print("Empty artwork lists:",
      artwork_lists.apply(len).eq(0).sum())

print("Nonempty artwork lists:",
      artwork_lists.apply(len).gt(0).sum())

print("Total artwork references:",
      artwork_lists.apply(len).sum())

print("Unique referenced artworks:",
      len(set(
          artwork_id
          for ids in artwork_lists
          for artwork_id in ids
      )))


# Inspect whether artworks have multiple artists
print("\n===== MULTIPLE ARTISTS =====")

artist_lists = artworks["artist_ids"].apply(parse_ids)

print("Artworks with multiple artist IDs:",
      artist_lists.apply(len).gt(1).sum())

print("Artworks with no artist IDs:",
      artist_lists.apply(len).eq(0).sum())


print("\nCleaning inspection complete.")