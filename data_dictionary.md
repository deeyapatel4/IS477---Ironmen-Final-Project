
# Data Dictionary

## 1. Overview

This document describes the datasets used in the Ironmen IS 477 final project, which examines artist and artwork representation across documented exhibitions at the Art Institute of Chicago.

The project integrates three types of museum records:

- Exhibitions
- Artworks
- Agents

Agents include individual artists, organizations, cultures, and other entities associated with artworks.

Data was collected from the Art Institute of Chicago API on December 7, 2026. Original data snapshots are preserved separately from cleaned and integrated datasets.

## 2. Dataset Inventory

| File | Records | Description |
|---|---:|---|
| `data/artworks.csv` | 200 | Initial artwork sample |
| `data/agents.csv` | 200 | Initial agent sample |
| `data/exhibitions.csv` | 200 | Initial exhibition sample |
| `data/linked/artworks.csv` | 6152 | Expanded artwork records collected using exhibition references |
| `data/linked/agents.csv` | 1478 | Expanded agent records |
| `data/linked/exhibitions.csv` | 1000 | Expanded exhibition records |
| `data/supplemental/agents.csv` | 74 | Additional agents collected to resolve missing artist relationships |
| `data/cleaned/artworks.csv` | 6152 | Cleaned artwork records |
| `data/cleaned/agents.csv` | 1552 | Combined and cleaned agent records |
| `data/cleaned/exhibitions.csv` | 1000 | Cleaned exhibition records |
| `data/integrated/exhibition_artworks.csv` | 6436 | Exhibition-artwork relationships |
| `data/integrated/integrated_data.csv` | 6687 | Expanded exhibition-artwork-agent relationships |

The initial samples are retained for transparency but are not used as the primary inputs for the final analysis.

The final workflow uses the expanded linked datasets and supplemental agent records.

## 3. Data Format and Missing Values

All tabular datasets are stored as CSV files.

The following logical data types are used throughout this dictionary:

- Integer: Whole-number identifiers, years, and counts.
- String: Names, descriptions, categories, and other text.
- Boolean: True or False indicators.
- Date: Calendar date formatted as YYYY-MM-DD.
- Timestamp: Date and time information supplied by the source.
- JSON array: A list of identifiers serialized as text within a CSV field.
- Decimal: Numeric values that may contain fractional components.

CSV files do not enforce data types. These descriptions represent the intended meaning of each variable.

Missing values are generally represented by blank CSV fields and interpreted as missing values by pandas.

Empty identifier lists are represented as `[]`. An empty list indicates that no relationships were recorded in that field.

Missing classifications, styles, and biographical years are not replaced with invented values.

The derived artwork category uses `Unknown` when the original artwork type is missing.

## 4. Cleaned Artworks

File: [data/cleaned/artworks.csv](data/cleaned/artworks.csv)

Records: 6152

Columns: 19

Primary key: `id`

Each row represents one unique artwork.

| Variable | Type | Description |
|---|---|---|
| id | Integer | Unique artwork identifier assigned by the museum |
| title | String | Artwork title |
| artist_id | Integer | Primary artist identifier supplied by the museum |
| artist_title | String | Primary artist name or title |
| artist_ids | JSON array | List of all recorded artist identifiers associated with the artwork |
| date_start | Integer | Beginning year of the artwork's recorded creation date or date range |
| date_end | Integer | Ending year of the artwork's recorded creation date or date range |
| date_display | String | Human-readable creation date or date range |
| artwork_type_title | String | Original artwork type supplied by the museum |
| classification_title | String | Original artwork classification |
| style_title | String | Recorded artistic style |
| department_title | String | Museum department associated with the artwork |
| place_of_origin | String | Recorded geographic origin of the artwork |
| source_updated_at | Timestamp | Source-system update timestamp supplied by the API |
| updated_at | Timestamp | Record update timestamp supplied by the API |
| timestamp | Timestamp | Additional record timestamp supplied by the API |
| artwork_category | String | Broad analytical category derived from artwork_type_title |
| artist_count | Integer | Number of entries in the artwork's artist_ids list |
| has_artist_reference | Boolean | True when artist_count is greater than zero |

### Cleaning and transformations

- Selected relevant columns from the original artwork dataset.
- Converted artwork and primary artist identifiers to nullable integers.
- Removed leading and trailing whitespace from selected text fields.
- Converted blank text values to missing values.
- Standardized creation years as nullable integers.
- Converted artist identifier lists into JSON-formatted arrays.
- Created artwork_category from artwork_type_title.
- Assigned Unknown when artwork_type_title was missing.
- Created artist_count and has_artist_reference.
- Verified that artwork identifiers were unique and nonmissing.

All 6152 artwork records were preserved.

### Known limitations

- 200 artworks have missing classification information.
- 3978 artworks have missing style information.
- One artwork has an unknown broad artwork category.
- 368 artworks have no recorded artist identifiers.
- 160 artworks have multiple recorded artist identifiers.

Artwork types are used as broad analytical categories because style information is frequently missing.

## 5. Cleaned Agents

File: [data/cleaned/agents.csv](data/cleaned/agents.csv)

Records: 1552

Columns: 10

Primary key: `id`

Each row represents one unique museum agent.

| Variable | Type | Description |
|---|---|---|
| id | Integer | Unique agent identifier assigned by the museum |
| title | String | Agent name or title |
| is_artist | Boolean | Source-provided indicator of whether the agent is classified as an artist |
| agent_type_title | String | Agent type, such as Individual, Culture, or Corporate Body |
| birth_date | Integer | Recorded birth year, when available |
| death_date | Integer | Recorded death year, when available |
| source_updated_at | Timestamp | Source-system update timestamp supplied by the API |
| updated_at | Timestamp | Record update timestamp supplied by the API |
| timestamp | Timestamp | Additional record timestamp supplied by the API |
| is_individual | Boolean | True when agent_type_title equals Individual |

### Cleaning and transformations

- Combined 1478 original linked agents with 74 supplemental agents.
- Verified that the two datasets did not contain overlapping identifiers.
- Selected relevant columns.
- Standardized agent identifiers as nullable integers.
- Removed leading and trailing whitespace from selected text fields.
- Standardized birth and death years as nullable integers.
- Preserved missing biographical information.
- Created is_individual to distinguish individual agents from other agent types.
- Verified that agent identifiers were unique and nonmissing.

All 1552 combined agent records were preserved.

### Known limitations

- 279 agents have missing birth years.
- 533 agents have missing death years.
- 1419 agents are classified as individuals.
- Not every agent represents an individual person.

A missing death year does not necessarily indicate that an individual is alive.

Birth-period analysis includes only represented individual agents with known birth years.

## 6. Cleaned Exhibitions

File: [data/cleaned/exhibitions.csv](data/cleaned/exhibitions.csv)

Records: 1000

Columns: 17

Primary key: `id`

Each row represents one unique exhibition record.

| Variable | Type | Description |
|---|---|---|
| id | Integer | Unique exhibition identifier assigned by the museum |
| title | String | Exhibition title |
| aic_start_at | Date | Standardized exhibition start date in Chicago local time |
| aic_end_at | Date | Standardized exhibition end date in Chicago local time |
| status | String | Exhibition status supplied by the museum |
| artwork_ids | JSON array | List of recorded artwork identifiers associated with the exhibition |
| source_updated_at | Timestamp | Source-system update timestamp supplied by the API |
| updated_at | Timestamp | Record update timestamp supplied by the API |
| timestamp | Timestamp | Additional record timestamp supplied by the API |
| original_start_at | Timestamp | Original exhibition start value before date standardization |
| original_end_at | Timestamp | Original exhibition end value before date standardization |
| exhibition_year | Integer | Calendar year derived from the standardized start date |
| exhibition_decade | Integer | Beginning year of the exhibition's decade |
| missing_start_date | Boolean | True when the exhibition start date is missing or cannot be parsed |
| is_future_exhibition | Boolean | True when the start date is after December 7, 2026 |
| artwork_count | Integer | Number of entries in the artwork_ids list |
| has_artwork_reference | Boolean | True when artwork_count is greater than zero |

### Cleaning and transformations

- Selected relevant exhibition columns.
- Standardized exhibition identifiers as nullable integers.
- Removed leading and trailing whitespace from selected text fields.
- Preserved original start and end values.
- Parsed exhibition dates and converted them to Chicago local time.
- Formatted standardized dates as YYYY-MM-DD.
- Derived exhibition_year and exhibition_decade from the start date.
- Flagged missing or invalid start dates.
- Flagged exhibitions starting after the fixed collection date.
- Standardized artwork identifier lists as JSON arrays.
- Created artwork_count and has_artwork_reference.
- Verified that exhibition identifiers were unique and nonmissing.

All 1000 exhibition records were preserved.

### Known limitations

- Eight exhibitions have missing or invalid start dates.
- Seven exhibitions have future start dates.
- 820 exhibitions have empty artwork reference lists.
- 180 exhibitions contain recorded artwork references.

An empty artwork reference list does not mean that the exhibition contained no artworks. It means that no artwork identifiers were recorded in the collected data.

## 7. Integrated Exhibition-Artwork Dataset

File: [data/integrated/exhibition_artworks.csv](data/integrated/exhibition_artworks.csv)

Records: 6436

Composite key: `exhibition_id`, `artwork_id`

Each row represents one unique exhibition-artwork relationship.

The dataset is created by expanding the artwork_ids lists from the cleaned exhibition dataset and joining them to the cleaned artwork dataset.

### Exhibition variables

| Variable | Type | Description |
|---|---|---|
| exhibition_id | Integer | Unique exhibition identifier |
| exhibition_title | String | Exhibition title |
| aic_start_at | Date | Standardized exhibition start date |
| aic_end_at | Date | Standardized exhibition end date |
| status | String | Source-provided exhibition status |
| artwork_id | Integer | Identifier of the artwork associated with the exhibition |
| exhibition_source_updated_at | Timestamp | Exhibition source-system update timestamp |
| exhibition_updated_at | Timestamp | Exhibition record update timestamp |
| exhibition_timestamp | Timestamp | Exhibition timestamp supplied by the API |
| original_start_at | Timestamp | Original exhibition start value |
| original_end_at | Timestamp | Original exhibition end value |
| exhibition_year | Integer | Exhibition start year |
| exhibition_decade | Integer | Beginning year of the exhibition decade |
| missing_start_date | Boolean | Missing or invalid start-date indicator |
| is_future_exhibition | Boolean | Future exhibition indicator |
| artwork_count | Integer | Number of recorded artwork references in the exhibition |
| has_artwork_reference | Boolean | Whether the exhibition has recorded artwork references |

### Artwork variables

| Variable | Type | Description |
|---|---|---|
| artwork_title | String | Artwork title |
| primary_artist_id | Integer | Original primary artist identifier |
| primary_artist_title | String | Original primary artist name or title |
| artist_ids | JSON array | List of recorded artist identifiers associated with the artwork |
| date_start | Integer | Beginning year of the artwork's creation date range |
| date_end | Integer | Ending year of the artwork's creation date range |
| date_display | String | Human-readable artwork creation date |
| artwork_type_title | String | Original museum artwork type |
| classification_title | String | Original museum artwork classification |
| style_title | String | Recorded artistic style |
| department_title | String | Museum department associated with the artwork |
| place_of_origin | String | Recorded geographic origin |
| artwork_source_updated_at | Timestamp | Artwork source-system update timestamp |
| artwork_updated_at | Timestamp | Artwork record update timestamp |
| artwork_timestamp | Timestamp | Artwork timestamp supplied by the API |
| artwork_category | String | Derived broad artwork category |
| artist_count | Integer | Number of recorded artist identifiers |
| has_artist_reference | Boolean | Whether the artwork has recorded artist identifiers |
| artwork_match | String | Indicator of whether the artwork reference matched an artwork record |

### Artwork match values

| Value | Meaning |
|---|---|
| both | Artwork reference successfully matched a cleaned artwork record |
| left_only | Artwork reference did not match a cleaned artwork record |

All 6436 exhibition-artwork relationships successfully matched artwork records.

Exhibitions without artwork references remain in the cleaned exhibition dataset but do not produce rows in this relationship dataset.

An artwork may appear in multiple exhibitions. Therefore, relationship counts are not necessarily counts of unique artworks.

## 8. Integrated Exhibition-Artwork-Agent Dataset

File: [data/integrated/integrated_data.csv](data/integrated/integrated_data.csv)

Records: 6687

Relationship identifiers: `exhibition_id`, `artwork_id`, `artist_id`

Each row represents an exhibition-artwork-artist relationship or an exhibition-artwork relationship for which no artist identifier was recorded.

This dataset is created by expanding artist_ids from the exhibition-artwork dataset and joining the resulting identifiers to the cleaned agent dataset.

All variables from Section 7 are retained except artist_ids, which is expanded into individual artist_id values.

The following additional or transformed variables are included.

| Variable | Type | Description |
|---|---|---|
| artist_id | Integer | Individual agent identifier expanded from the artwork's artist_ids list |
| agent_name | String | Matched agent name or title |
| is_artist | Boolean | Source-provided artist indicator |
| agent_type_title | String | Type of matched agent |
| birth_date | Integer | Recorded agent birth year |
| death_date | Integer | Recorded agent death year |
| agent_source_updated_at | Timestamp | Agent source-system update timestamp |
| agent_updated_at | Timestamp | Agent record update timestamp |
| agent_timestamp | Timestamp | Agent timestamp supplied by the API |
| is_individual | Boolean | Whether the matched agent is classified as an individual |
| agent_match | String | Indicator of whether an artist identifier matched an agent record |
| fully_matched | Boolean | True when both artwork_match and agent_match equal both |

### Agent match values

| Value | Meaning |
|---|---|
| both | Artist identifier successfully matched an agent record |
| left_only | No agent record was matched, including rows without an artist identifier |

### Integration results

| Measure | Value |
|---|---:|
| Total integrated rows | 6687 |
| Fully matched rows | 6312 |
| Rows without artist identifiers | 375 |
| Rows with artist identifiers but no matching agent | 0 |
| Unique fully matched exhibitions | 176 |
| Unique fully matched artworks | 5784 |
| Unique fully matched agents | 1552 |
| Fully matched row rate | 94.39% |

All available artist identifiers were successfully matched after supplemental agent acquisition.

Rows without artist identifiers were preserved rather than discarded.

The combination of exhibition_id, artwork_id, and artist_id identifies relationship rows, but artist_id may be missing.

## 9. Relationships Between Datasets

The integration process uses museum-provided identifiers.

### Exhibition-to-artwork relationship

- Source: exhibitions.artwork_ids
- Target: artworks.id
- Relationship: many-to-many

An exhibition may contain multiple artworks, and an artwork may appear in multiple exhibitions.

### Artwork-to-agent relationship

- Source: artworks.artist_ids
- Target: agents.id
- Relationship: many-to-many

An artwork may be associated with multiple agents, and an agent may be associated with multiple artworks.

The primary artist identifier is preserved separately from the expanded artist relationships.

Both integration operations use left joins and validate the uniqueness of identifiers in the target datasets.

Duplicate exhibition-artwork pairs and duplicate exhibition-artwork-artist relationships are checked during integration.

## 10. Analysis Outputs

Analysis tables are stored in [results/analysis/](results/analysis/).

| File | Description |
|---|---|
| analysis_summary.txt | Numerical findings and analytical limitations |
| artwork_category_counts.csv | Counts and percentages of artwork categories |
| artwork_categories_by_decade.csv | Artwork category relationship counts by exhibition decade |
| artwork_percentages_by_decade.csv | Artwork category percentages by exhibition decade |
| artists_by_decade.csv | Agent representation measures by exhibition decade |
| artist_birth_periods.csv | Distribution of individual artists across 50-year birth periods |
| exhibition_coverage_by_decade.csv | Availability of matched artwork relationships by exhibition decade |

### Analysis variables

| Variable | Type | Description |
|---|---|---|
| artwork_category | String | Broad artwork category |
| relationship_count | Integer | Number of exhibition-artwork relationships |
| percentage | Decimal | Percentage of the relevant analytical population |
| exhibition_decade | Integer | Beginning year of an exhibition decade |
| Print | Integer or decimal | Print relationship count or percentage |
| Photograph | Integer or decimal | Photograph relationship count or percentage |
| Drawing and Watercolor | Integer or decimal | Drawing and watercolor relationship count or percentage |
| Textile | Integer or decimal | Textile relationship count or percentage |
| Painting | Integer or decimal | Painting relationship count or percentage |
| Other | Integer or decimal | Combined count or percentage of remaining artwork categories |
| unique_agents | Integer | Number of distinct matched agent identifiers within a decade |
| exhibition_artist_pairs | Integer | Number of distinct exhibition-agent combinations within a decade |
| exhibitions_with_matched_agents | Integer | Number of exhibitions with at least one matched agent |
| mean_agents_per_exhibition | Decimal | Average number of distinct matched agents per exhibition with matched agents |
| birth_period | Integer | Beginning year of a 50-year birth period |
| unique_individual_artists | Integer | Number of distinct individual artists within a birth period |
| period_label | String | Human-readable birth-period label |
| total_collected_exhibitions | Integer | Number of historically eligible collected exhibitions within a decade |
| exhibitions_with_matched_artworks | Integer | Number of eligible exhibitions with matched artwork records |
| exhibitions_without_matched_artworks | Integer | Number of eligible exhibitions without matched artwork records |
| coverage_percentage | Decimal | Percentage of eligible exhibitions with matched artwork records |

### Historical analysis eligibility

Historical analysis excludes exhibitions with missing or invalid start dates and exhibitions starting after December 7, 2026.

The resulting analysis contains:

- 6433 historical exhibition-artwork relationships.
- 179 historical exhibitions with matched artworks.
- 6309 historical matched artist relationships.
- 1550 unique historical matched agents.
- 1266 unique represented individual artists with known birth years.

Historical eligibility is determined from recorded exhibition start dates rather than independent confirmation that exhibitions occurred.

## 11. Visualizations

Visualizations are stored in [results/figures/](results/figures/).

| File | Description |
|---|---|
| 01_artwork_categories.png | Most represented artwork categories |
| 02_artwork_categories_by_decade.png | Percentage distribution of artwork categories by decade |
| 03_artists_by_decade.png | Unique represented agents by exhibition decade |
| 04_artist_birth_periods.png | Birth periods of represented individual artists |
| 05_exhibition_coverage.png | Availability of artwork relationships by exhibition decade |

## 12. Data Quality and Provenance

The original API data is preserved separately from cleaned and integrated outputs.

SHA-256 checksum manifests are stored in:

- `data/linked/checksums.sha256`
- `data/supplemental/checksums.sha256`

These manifests verify the integrity of the preserved input snapshots.

Data processing is documented in:

- [download_linked_data.py](download_linked_data.py)
- [download_missing_agents.py](download_missing_agents.py)
- [data_quality_linked.py](data_quality_linked.py)
- [supplemental_quality.py](supplemental_quality.py)
- [inspect_cleaning.py](inspect_cleaning.py)
- [clean_data.py](clean_data.py)
- [integrate_data.py](integrate_data.py)
- [post_integration_quality.py](post_integration_quality.py)
- [verify_accuracy.py](verify_accuracy.py)
- [analyze_data.py](analyze_data.py)
- [verify_data.py](verify_data.py)
- [run_all.py](run_all.py)

Machine-readable descriptive metadata is available in [metadata.json](metadata.json).

## 13. Source Documentation

The original source is the Art Institute of Chicago API.

- API documentation: https://api.artic.edu/docs/
- Artworks: https://api.artic.edu/api/v1/artworks
- Agents: https://api.artic.edu/api/v1/agents
- Exhibitions: https://api.artic.edu/api/v1/exhibitions

The API documentation provides additional information about original source fields that are not retained in the cleaned datasets.

## 14. Interpretation Limitations

The project represents a documented subset of the museum's exhibition history.

Although all recorded artwork and artist identifiers were successfully matched, many collected exhibitions lack artwork references entirely.

Only 18.17% of historically eligible collected exhibitions have matched artwork records.

Artwork style information is frequently missing, so broad artwork types are used for category analysis.

Agent counts may include organizations, cultures, and other non-individual entities.

The 2020s decade is incomplete as of the collection date.

Results should not be generalized to the museum's complete exhibition history.
