import pandas as pd
import ast

# Load the three original datasets
artworks = pd.read_csv("data/linked/artworks.csv")
agents = pd.read_csv("data/linked/agents.csv")
exhibitions = pd.read_csv("data/linked/exhibitions.csv")

# Convert stored artwork ID lists into Python lists
def parse_ids(value):
    if pd.isna(value):
        return []
    return ast.literal_eval(value)

exhibitions["artwork_ids"] = exhibitions["artwork_ids"].apply(parse_ids)

artwork_ids = set(artworks["id"].dropna())
agent_ids = set(agents["id"].dropna())

# Check exhibition completeness
empty_exhibitions = exhibitions["artwork_ids"].apply(len).eq(0)

print("Total artworks:", len(artworks))
print("Total agents:", len(agents))
print("Total exhibitions:", len(exhibitions))
print("Empty artwork lists:", empty_exhibitions.sum())
print("Nonempty artwork lists:", (~empty_exhibitions).sum())

# Check overlap between exhibitions and artworks
matched_exhibitions = exhibitions["artwork_ids"].apply(
    lambda ids: any(i in artwork_ids for i in ids)
)

print("Exhibitions matching artworks:", matched_exhibitions.sum())

# Check overlap between artworks and agents
matched_artists = artworks["artist_id"].isin(agent_ids)

print("Artworks matching agents:", matched_artists.sum())

# Integrate all three datasets
links = exhibitions[["id", "artwork_ids"]].explode("artwork_ids")
links = links.dropna(subset=["artwork_ids"])

links = links.rename(columns={
    "id": "exhibition_id",
    "artwork_ids": "artwork_id"
})

artwork_records = artworks[["id", "artist_id"]].rename(
    columns={"id": "artwork_id"}
).dropna(subset=["artwork_id", "artist_id"])

agent_records = agents[["id"]].rename(
    columns={"id": "artist_id"}
).dropna()

integrated = links.merge(
    artwork_records, on="artwork_id", how="inner"
).merge(
    agent_records, on="artist_id", how="inner"
).drop_duplicates()

print("Fully matched records:", len(integrated))
print("Fully matched exhibitions:", integrated["exhibition_id"].nunique())

print("\nUNIQUE RECORD COUNTS")
print("Unique artworks:", artworks["id"].nunique())
print("Unique agents:", agents["id"].nunique())
print("Unique exhibitions:", exhibitions["id"].nunique())

print("\nDUPLICATE ID COUNTS")
print("Duplicate artwork IDs:", artworks["id"].duplicated().sum())
print("Duplicate agent IDs:", agents["id"].duplicated().sum())
print("Duplicate exhibition IDs:", exhibitions["id"].duplicated().sum())

print("\nINTEGRATION RATES")
print(
    "Exhibition integration rate:",
    round(
        integrated["exhibition_id"].nunique()
        / exhibitions["id"].nunique() * 100, 2
    ),
    "%"
)

print(
    "Artwork-to-agent match rate:",
    round(matched_artists.mean() * 100, 2),
    "%"
)