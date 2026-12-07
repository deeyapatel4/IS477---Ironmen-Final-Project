
import hashlib
from pathlib import Path

manifests = [
    Path("data/linked/checksums.sha256"),
    Path("data/supplemental/checksums.sha256")
]

report = []
failed = []


def log(message):
    print(message)
    report.append(str(message))


def calculate_sha256(path):
    sha256 = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(
            lambda: file.read(1024 * 1024),
            b""
        ):
            sha256.update(chunk)

    return sha256.hexdigest()


log("===== DATA INTEGRITY VERIFICATION =====")

checked = 0
passed = 0

for manifest in manifests:

    log(f"\nChecking manifest: {manifest}")

    if not manifest.is_file():
        failed.append(str(manifest))
        log(f"Missing manifest: {manifest}")
        continue

    for line in manifest.read_text(
        encoding="utf-8"
    ).splitlines():

        if not line.strip():
            continue

        expected_hash, filename = line.split(
            maxsplit=1
        )

        path = Path(filename.lstrip("*"))

        checked += 1

        if not path.is_file():
            log(f"{path}: MISSING")
            failed.append(str(path))
            continue

        actual_hash = calculate_sha256(path)

        if actual_hash == expected_hash:
            log(f"{path}: OK")
            passed += 1

        else:
            log(f"{path}: FAILED")
            failed.append(str(path))


log("\n===== VERIFICATION SUMMARY =====")

log(f"Files checked: {checked}")
log(f"Files passed: {passed}")
log(f"Verification failures: {len(failed)}")

if failed:
    log("Data integrity verification failed.")
else:
    log("All input data integrity checks passed.")

results_folder = Path("results")
results_folder.mkdir(exist_ok=True)

(results_folder / "integrity_verification.txt").write_text(
    "\n".join(report) + "\n",
    encoding="utf-8"
)

if failed:
    raise SystemExit(1)

print("\nData integrity verification complete.")
