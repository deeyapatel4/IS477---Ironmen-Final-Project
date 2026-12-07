
import pandas as pd
from pathlib import Path

original = pd.read_csv(
    "data/linked/agents.csv"
)

supplemental = pd.read_csv(
    "data/supplemental/agents.csv"
)

requested = pd.read_csv(
    "data/supplemental/requested_artist_ids.csv"
)

combined = pd.concat(
    [original, supplemental],
    ignore_index=True
)

report = []


def log(message):
    print(message)
    report.append(str(message))


log("===== SUPPLEMENTAL DATA QUALITY =====")

log(f"Original agent records: {len(original)}")
log(f"Supplemental agent records: {len(supplemental)}")
log(f"Combined agent records: {len(combined)}")

log("\n===== COMPLETENESS =====")

for column in [
    "id",
    "title",
    "is_artist",
    "agent_type_title",
    "birth_date",
    "death_date"
]:
    missing = supplemental[column].isna().sum()

    percentage = (
        missing / len(supplemental) * 100
    )

    log(
        f"{column}: {missing} missing "
        f"({percentage:.2f}%)"
    )


log("\n===== CONSISTENCY =====")

log(
    "Supplemental duplicate rows: "
    f"{supplemental.duplicated().sum()}"
)

log(
    "Supplemental duplicate IDs: "
    f"{supplemental['id'].duplicated().sum()}"
)

overlap = set(original["id"]).intersection(
    set(supplemental["id"])
)

log(f"Overlapping original and supplemental IDs: {len(overlap)}")

log(
    "Combined duplicate IDs: "
    f"{combined['id'].duplicated().sum()}"
)


log("\n===== ACCURACY AND VALIDITY =====")

birth = pd.to_numeric(
    supplemental["birth_date"],
    errors="coerce"
)

death = pd.to_numeric(
    supplemental["death_date"],
    errors="coerce"
)

invalid_years = (birth > death).sum()

log(f"Birth years after death years: {invalid_years}")

log(
    "Missing supplemental identifiers: "
    f"{supplemental['id'].isna().sum()}"
)

log(
    "These checks assess internal validity, "
    "not independent historical accuracy."
)


log("\n===== TIMELINESS =====")

for column in [
    "source_updated_at",
    "updated_at",
    "timestamp"
]:
    dates = pd.to_datetime(
        supplemental[column],
        errors="coerce",
        format="mixed",
        utc=True
    )

    log(f"\n{column}")
    log(f"Earliest: {dates.min()}")
    log(f"Latest: {dates.max()}")
    log(f"Missing or invalid: {dates.isna().sum()}")


log("\n===== INTEGRATION FEASIBILITY =====")

log(f"Requested ID records: {len(requested)}")

requested_ids = set(
    requested["artist_id"].astype(int)
)

retrieved_ids = set(
    supplemental["id"].astype(int)
)

missing_ids = requested_ids - retrieved_ids
unexpected_ids = retrieved_ids - requested_ids

log(f"Requested IDs successfully matched: {len(requested_ids & retrieved_ids)}")
log(f"Missing requested IDs: {len(missing_ids)}")
log(f"Unexpected retrieved IDs: {len(unexpected_ids)}")

assert requested_ids == retrieved_ids, (
    "Requested and retrieved artist IDs do not match."
)

log(
    "Requested ID file columns: "
    f"{requested.columns.tolist()}"
)

log(
    "Unique supplemental agent IDs: "
    f"{supplemental['id'].nunique()}"
)

log(
    "Combined unique agent IDs: "
    f"{combined['id'].nunique()}"
)

log(
    "Supplemental records are preserved "
    "separately from the original input data."
)

results_folder = Path("results")
results_folder.mkdir(exist_ok=True)

(results_folder / "supplemental_quality.txt").write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

print("\nSupplemental quality assessment complete.")
