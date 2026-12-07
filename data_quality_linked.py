import pandas as pd
from pathlib import Path

datasets = {
    "Artworks": "data/linked/artworks.csv",
    "Agents": "data/linked/agents.csv",
    "Exhibitions": "data/linked/exhibitions.csv"
}

important_columns = {
    "Artworks": [
        "id", "title", "artist_id", "artist_title",
        "style_title", "classification_title",
        "date_start", "date_end", "place_of_origin"
    ],
    "Agents": [
        "id", "title", "is_artist",
        "birth_date", "death_date"
    ],
    "Exhibitions": [
        "id", "title", "artwork_ids",
        "aic_start_at", "aic_end_at"
    ]
}

print("LINKED DATASETS: PRE-INTEGRATION QUALITY ASSESSMENT")

for name, path in datasets.items():
    df = pd.read_csv(path)

    print(f"\n{'=' * 60}")
    print(name.upper())
    print("=" * 60)

    # General dataset information
    print("\nGENERAL INFORMATION")
    print("File:", path)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("File size (bytes):", Path(path).stat().st_size)

    # Completeness
    print("\nCOMPLETENESS")

    for col in important_columns[name]:
        if col in df.columns:
            values = df[col].astype("string").str.strip()

            missing = (
                values.isna()
                | values.isin(["", "[]", "{}", "null", "None"])
            )

            count = missing.sum()
            percent = missing.mean() * 100

            print(f"{col}: {count} missing ({percent:.2f}%)")
        else:
            print(f"{col}: Column not available")

    print("\nTop 10 columns with null values:")
    print(df.isna().sum().sort_values(ascending=False).head(10))

    # Consistency
    print("\nCONSISTENCY")
    print("Duplicate rows:", df.duplicated().sum())
    print("Duplicate IDs:", df["id"].duplicated().sum())
    print("Missing IDs:", df["id"].isna().sum())

    print("\nColumn data types:")
    print(df[important_columns[name]].dtypes
          if all(c in df.columns for c in important_columns[name])
          else df.dtypes)

    # Accuracy and plausibility checks
    print("\nACCURACY AND PLAUSIBILITY")

    if name == "Artworks":
        start = pd.to_numeric(df["date_start"], errors="coerce")
        end = pd.to_numeric(df["date_end"], errors="coerce")

        print("Start year after end year:", (start > end).sum())

    elif name == "Agents":
        birth = pd.to_numeric(df["birth_date"], errors="coerce")
        death = pd.to_numeric(df["death_date"], errors="coerce")

        print("Birth year after death year:", (birth > death).sum())

    elif name == "Exhibitions":
        start = pd.to_datetime(
            df["aic_start_at"], errors="coerce",
            format="mixed", utc=True
        )
        end = pd.to_datetime(
            df["aic_end_at"], errors="coerce",
            format="mixed", utc=True
        )

        print("Start date after end date:", (start > end).sum())

    # Timeliness
    print("\nTIMELINESS")

    for col in ["source_updated_at", "updated_at", "timestamp"]:
        if col in df.columns:
            dates = pd.to_datetime(
                df[col], errors="coerce",
                format="mixed", utc=True
            )

            print(f"\n{col}:")
            print("Earliest:", dates.min())
            print("Latest:", dates.max())
            print("Missing or invalid:", dates.isna().sum())

    # Column names
    print("\nCOLUMN NAMES")
    print(df.columns.tolist())

print("\nData quality assessment complete.")