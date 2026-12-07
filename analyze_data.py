
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

# Output folders
analysis_folder = Path("results/analysis")
figures_folder = Path("results/figures")

analysis_folder.mkdir(parents=True, exist_ok=True)
figures_folder.mkdir(parents=True, exist_ok=True)

# Load datasets
artworks = pd.read_csv(
    "data/integrated/exhibition_artworks.csv"
)

artists = pd.read_csv(
    "data/integrated/integrated_data.csv"
)

exhibitions = pd.read_csv(
    "data/cleaned/exhibitions.csv"
)

report = []


def log(message):
    print(message)
    report.append(str(message))


def save_figure(fig, filename):
    fig.tight_layout()

    fig.savefig(
        figures_folder / filename,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)


# ==========================================
# STEP 1: FILTER HISTORICAL RECORDS
# ==========================================

historical_artworks = artworks[
    artworks["artwork_match"].eq("both")
    & artworks["is_future_exhibition"].eq(False)
    & artworks["exhibition_year"].notna()
].copy()

historical_artists = artists[
    artists["fully_matched"].eq(True)
    & artists["is_future_exhibition"].eq(False)
    & artists["exhibition_year"].notna()
].copy()

historical_exhibitions = exhibitions[
    exhibitions["is_future_exhibition"].eq(False)
    & exhibitions["exhibition_year"].notna()
].copy()

# Prevent duplicate artwork counting
assert not historical_artworks.duplicated(
    ["exhibition_id", "artwork_id"]
).any()

# Standardize decade values
for df in [
    historical_artworks,
    historical_artists,
    historical_exhibitions
]:
    df["exhibition_decade"] = (
        df["exhibition_decade"].astype(int)
    )

log("===== HISTORICAL ANALYSIS =====")

log(
    "Historical exhibition-artwork relationships: "
    f"{len(historical_artworks)}"
)

log(
    "Historical exhibitions with matched artworks: "
    f"{historical_artworks['exhibition_id'].nunique()}"
)

log(
    "Historical matched artist relationships: "
    f"{len(historical_artists)}"
)

log(
    "Unique historical matched agents: "
    f"{historical_artists['artist_id'].nunique()}"
)

log(
    "Earliest represented exhibition year: "
    f"{historical_artworks['exhibition_year'].min():.0f}"
)

log(
    "Latest represented exhibition year: "
    f"{historical_artworks['exhibition_year'].max():.0f}"
)


# ==========================================
# STEP 2: ARTWORK CATEGORY FREQUENCIES
# ==========================================

category_counts = (
    historical_artworks["artwork_category"]
    .value_counts()
    .rename_axis("artwork_category")
    .reset_index(name="relationship_count")
)

category_counts["percentage"] = (
    category_counts["relationship_count"]
    / len(historical_artworks)
    * 100
)

category_counts.to_csv(
    analysis_folder / "artwork_category_counts.csv",
    index=False
)

log("\n===== ARTWORK CATEGORY REPRESENTATION =====")

log(
    category_counts.head(10).to_string(
        index=False
    )
)

top_three_percentage = (
    category_counts.head(3)["percentage"].sum()
)

log(
    "Combined percentage of top three categories: "
    f"{top_three_percentage:.2f}%"
)

top_categories = (
    category_counts.head(10)
    .sort_values("relationship_count")
)

fig, ax = plt.subplots(figsize=(10, 6))

ax.barh(
    top_categories["artwork_category"],
    top_categories["relationship_count"],
    color="#416B91"
)

ax.set_title(
    "Most Represented Artwork Categories"
)

ax.set_xlabel(
    "Exhibition-artwork relationships"
)

ax.bar_label(
    ax.containers[0],
    padding=3,
    fontsize=9
)

ax.margins(x=0.15)

save_figure(
    fig,
    "01_artwork_categories.png"
)


# ==========================================
# STEP 3: ARTWORK CATEGORIES OVER TIME
# ==========================================

# Keep the five most frequent categories
# and combine remaining categories as Other
top_five = (
    category_counts.head(5)["artwork_category"]
    .tolist()
)

historical_artworks["analysis_category"] = (
    historical_artworks["artwork_category"]
    .where(
        historical_artworks[
            "artwork_category"
        ].isin(top_five),
        "Other"
    )
)

decade_counts = pd.crosstab(
    historical_artworks["exhibition_decade"],
    historical_artworks["analysis_category"]
)

decade_counts = decade_counts.reindex(
    columns=top_five + ["Other"],
    fill_value=0
)

decade_percentages = (
    decade_counts.div(
        decade_counts.sum(axis=1),
        axis=0
    ) * 100
)

decade_counts.to_csv(
    analysis_folder / "artwork_categories_by_decade.csv"
)

decade_percentages.to_csv(
    analysis_folder / "artwork_percentages_by_decade.csv"
)

log("\n===== ARTWORK COUNTS BY DECADE =====")

log(decade_counts.to_string())

log("\n===== ARTWORK PERCENTAGES BY DECADE =====")

log(decade_percentages.round(2).to_string())

fig, ax = plt.subplots(figsize=(12, 7))

decade_percentages.plot(
    kind="bar",
    stacked=True,
    ax=ax,
    colormap="tab20c",
    width=0.8
)

ax.set_title(
    "Artwork Category Representation by Exhibition Decade"
)

ax.set_xlabel("Exhibition decade")
ax.set_ylabel("Percentage of artwork relationships")
ax.set_ylim(0, 100)

ax.legend(
    title="Artwork category",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.setp(
    ax.get_xticklabels(),
    rotation=45,
    ha="right"
)

save_figure(
    fig,
    "02_artwork_categories_by_decade.png"
)


# ==========================================
# STEP 4: ARTIST REPRESENTATION OVER TIME
# ==========================================

# Count each artist once within an exhibition
artist_exhibition_pairs = (
    historical_artists.drop_duplicates(
        ["exhibition_id", "artist_id"]
    )
)

artist_decades = (
    artist_exhibition_pairs.groupby(
        "exhibition_decade"
    )
    .agg(
        unique_agents=("artist_id", "nunique"),
        exhibition_artist_pairs=("artist_id", "size"),
        exhibitions_with_matched_agents=(
            "exhibition_id", "nunique"
        )
    )
    .reset_index()
)

artist_decades["mean_agents_per_exhibition"] = (
    artist_decades["exhibition_artist_pairs"]
    / artist_decades["exhibitions_with_matched_agents"]
)

artist_decades.to_csv(
    analysis_folder / "artists_by_decade.csv",
    index=False
)

log("\n===== ARTIST REPRESENTATION BY DECADE =====")

log(
    artist_decades.round(2).to_string(
        index=False
    )
)

fig, ax = plt.subplots(figsize=(11, 6))

ax.bar(
    artist_decades["exhibition_decade"].astype(str),
    artist_decades["unique_agents"],
    color="#416B91"
)

ax.set_title(
    "Unique Represented Agents by Exhibition Decade"
)

ax.set_xlabel("Exhibition decade")
ax.set_ylabel("Unique matched agents")

plt.setp(
    ax.get_xticklabels(),
    rotation=45,
    ha="right"
)

save_figure(
    fig,
    "03_artists_by_decade.png"
)


# ==========================================
# STEP 5: INDIVIDUAL ARTIST BIRTH PERIODS
# ==========================================

individual_artists = historical_artists[
    historical_artists["agent_type_title"].eq("Individual")
    & historical_artists["birth_date"].notna()
].copy()

# Count each individual artist only once
individual_artists = (
    individual_artists.drop_duplicates("artist_id")
)

individual_artists["birth_year"] = (
    individual_artists["birth_date"].astype(int)
)

# Group birth years into 50-year periods
individual_artists["birth_period"] = (
    individual_artists["birth_year"] // 50 * 50
)

birth_periods = (
    individual_artists.groupby("birth_period")
    .size()
    .reset_index(name="unique_individual_artists")
)

birth_periods["period_label"] = (
    birth_periods["birth_period"].astype(str)
    + " to "
    + (birth_periods["birth_period"] + 49).astype(str)
)

birth_periods["percentage"] = (
    birth_periods["unique_individual_artists"]
    / len(individual_artists)
    * 100
)

birth_periods.to_csv(
    analysis_folder / "artist_birth_periods.csv",
    index=False
)

log("\n===== INDIVIDUAL ARTIST BIRTH PERIODS =====")

log(
    "Unique individual artists with known birth years: "
    f"{len(individual_artists)}"
)

log(
    birth_periods.round(2).to_string(
        index=False
    )
)

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    birth_periods["period_label"],
    birth_periods["unique_individual_artists"],
    color="#416B91"
)

ax.set_title(
    "Birth Periods of Represented Individual Artists"
)

ax.set_xlabel("Birth period")
ax.set_ylabel("Unique individual artists")

plt.setp(
    ax.get_xticklabels(),
    rotation=60,
    ha="right"
)

save_figure(
    fig,
    "04_artist_birth_periods.png"
)


# ==========================================
# STEP 6: EXHIBITION COVERAGE BY DECADE
# ==========================================

coverage = (
    historical_exhibitions.groupby(
        "exhibition_decade"
    )["id"]
    .nunique()
    .rename("total_collected_exhibitions")
    .to_frame()
)

matched_exhibitions = (
    historical_artworks.groupby(
        "exhibition_decade"
    )["exhibition_id"]
    .nunique()
    .rename("exhibitions_with_matched_artworks")
)

coverage = coverage.join(
    matched_exhibitions,
    how="left"
)

coverage[
    "exhibitions_with_matched_artworks"
] = (
    coverage["exhibitions_with_matched_artworks"]
    .fillna(0)
    .astype(int)
)

coverage["exhibitions_without_matched_artworks"] = (
    coverage["total_collected_exhibitions"]
    - coverage["exhibitions_with_matched_artworks"]
)

coverage["coverage_percentage"] = (
    coverage["exhibitions_with_matched_artworks"]
    / coverage["total_collected_exhibitions"]
    * 100
)

coverage.to_csv(
    analysis_folder / "exhibition_coverage_by_decade.csv"
)

log("\n===== EXHIBITION COVERAGE BY DECADE =====")

log(coverage.round(2).to_string())

overall_coverage = (
    coverage["exhibitions_with_matched_artworks"].sum()
    / coverage["total_collected_exhibitions"].sum()
    * 100
)

log(
    "Overall historical exhibition coverage: "
    f"{overall_coverage:.2f}%"
)

fig, ax = plt.subplots(figsize=(12, 6))

coverage[
    [
        "exhibitions_with_matched_artworks",
        "exhibitions_without_matched_artworks"
    ]
].plot(
    kind="bar",
    stacked=True,
    color=["#416B91", "#D0D5DA"],
    ax=ax
)

ax.set_title(
    "Availability of Artwork Relationships by Exhibition Decade"
)

ax.set_xlabel("Exhibition decade")
ax.set_ylabel("Collected exhibitions")

ax.legend(
    ["With matched artworks", "Without matched artworks"]
)

plt.setp(
    ax.get_xticklabels(),
    rotation=45,
    ha="right"
)

save_figure(
    fig,
    "05_exhibition_coverage.png"
)


# ==========================================
# STEP 7: DOCUMENT LIMITATIONS
# ==========================================

log("\n===== ANALYSIS LIMITATIONS =====")

log(
    "The analysis excludes future-dated exhibitions "
    "and exhibitions without valid start years."
)

log(
    "Artwork counts represent exhibition-artwork "
    "relationships, not necessarily unique artworks."
)

log(
    "Artist counts use distinct agent identifiers "
    "within each exhibition decade."
)

log(
    "Agents may include individuals, organizations, "
    "cultures and other non-individual entities."
)

log(
    "Birth-period analysis includes only individual "
    "artists with known birth years."
)

log(
    "Artwork types are used as broad analytical "
    "categories because style information is incomplete."
)

log(
    "The 2020s decade is incomplete as of "
    "December 7, 2026."
)

log(
    "Results describe the documented subset and "
    "should not be generalized to all museum exhibitions."
)

log(
    "Historical eligibility is based on start dates, "
    "not independent confirmation that exhibitions occurred."
)

log("\nAnalysis complete.")

# Save numerical findings
(analysis_folder / "analysis_summary.txt").write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

print("\nAnalysis files saved to results/analysis/")
print("Visualizations saved to results/figures/")
