
import subprocess
import sys
from pathlib import Path

# Run all scripts relative to the project root
ROOT = Path(__file__).resolve().parent

# Required Python scripts in execution order
steps = [
    (
        "Verify input data integrity",
        "verify_data.py",
        None
    ),
    (
        "Assess original linked data quality",
        "data_quality_linked.py",
        "data_quality_linked_results.txt"
    ),
    (
        "Assess supplemental agent quality",
        "supplemental_quality.py",
        None
    ),
    (
        "Inspect data cleaning requirements",
        "inspect_cleaning.py",
        "cleaning_inspection_results.txt"
    ),
    (
        "Clean and standardize datasets",
        "clean_data.py",
        None
    ),
    (
        "Integrate cleaned datasets",
        "integrate_data.py",
        None
    ),
    (
        "Assess post-integration data quality",
        "post_integration_quality.py",
        None
    ),
    (
        "Analyze data and generate visualizations",
        "analyze_data.py",
        None
    )
]


def main():

    print("=" * 60)
    print("IS 477 FINAL PROJECT")
    print("Art Institute of Chicago Data Curation")
    print("=" * 60)

    print(f"Python version: {sys.version.split()[0]}")
    print(f"Project directory: {ROOT}")

    for index, (description, script, report) in enumerate(
        steps, start=1
    ):

        print("\n" + "=" * 60, flush=True)

        print(
            f"STEP {index}/{len(steps)}: {description}",
            flush=True
        )

        print(f"Running: {script}", flush=True)

        script_path = ROOT / script

        if not script_path.is_file():
            raise FileNotFoundError(
                f"Required script not found: {script}"
            )

        if report is None:

            subprocess.run(
                [sys.executable, str(script_path)],
                cwd=ROOT,
                check=True
            )

        else:

            result = subprocess.run(
                [sys.executable, str(script_path)],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True
            )

            print(result.stdout)

            if result.stderr:
                print(result.stderr, file=sys.stderr)

            (ROOT / report).write_text(
                result.stdout,
                encoding="utf-8"
            )

        print(f"Completed: {description}", flush=True)

    print("\n" + "=" * 60)
    print("WORKFLOW COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print("\nGenerated outputs:")
    print("data/cleaned/")
    print("data/integrated/")
    print("results/")
    print("results/analysis/")
    print("results/figures/")

    print(
        "\nThe workflow uses preserved input snapshots "
        "to reproduce the submitted results."
    )


if __name__ == "__main__":

    try:
        main()

    except subprocess.CalledProcessError as error:

        print(
            f"\nWORKFLOW FAILED: {error}",
            file=sys.stderr
        )

        sys.exit(error.returncode)
