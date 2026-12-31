
from pathlib import Path
import pandas as pd
from collections import Counter
import re


# ==================================================
# CONFIGURATION
# ==================================================

MAPPING_DIR = Path("data/raw/isl_data/mapping")

FILES = {
    "TRAIN": ("PersonDependentTrain.csv", "fold_0"),
    "TEST": ("PersonDependentTest.csv", "fold_2")
}


# ==================================================
# LABEL EXTRACTION
# ==================================================

def extract_label(path):

    filename = (
        str(path)
        .strip()
        .replace("\\", "/")
        .split("/")[-1]
    )

    # Pattern 1: Sign__session14__clip000.h5
    # Also supports Sign__session14__clip000_1.h5
    # and prefixed filenames.

    match = re.search(
        r"([A-Za-z][A-Za-z0-9]*)__session\d+__clip\d+(?:_\d+)?\.h5$",
        filename,
        re.IGNORECASE
    )

    if match:
        return match.group(1)

    # Pattern 2: Sign__000001.h5

    match = re.match(
        r"^([A-Za-z][A-Za-z0-9]*)__\d+\.h5$",
        filename,
        re.IGNORECASE
    )

    if match:
        return match.group(1)

    # Pattern 3: Sign__000003__other_information.h5

    match = re.match(
        r"^([A-Za-z][A-Za-z0-9]*)__\d+__",
        filename,
        re.IGNORECASE
    )

    if match:
        return match.group(1)

    # Pattern 4: I__clip023.h5

    match = re.match(
        r"^([A-Za-z][A-Za-z0-9]*)__clip\d+(?:_\d+)?\.h5$",
        filename,
        re.IGNORECASE
    )

    if match:
        return match.group(1)

    return None


# ==================================================
# MAPPING ANALYSIS
# ==================================================

def analyse_mapping(split_name, filename, column):

    print("\n" + "=" * 60)
    print(f"{split_name} MAPPING ANALYSIS")
    print("=" * 60)

    file_path = MAPPING_DIR / filename

    if not file_path.exists():
        print(f"ERROR: Mapping file not found: {file_path}")
        return None

    df = pd.read_csv(file_path)

    if column not in df.columns:
        print(f"ERROR: Column '{column}' not found.")
        print(f"Available columns: {list(df.columns)}")
        return None

    # Extract labels
    labels = df[column].apply(extract_label)

    # Identify actual HDF5 paths
    is_h5 = (
        df[column]
        .astype(str)
        .str.strip()
        .str.lower()
        .str.endswith(".h5")
    )

    metadata_count = (~is_h5).sum()

    # Failed extractions among actual HDF5 paths
    failed_recordings = is_h5 & labels.isna()

    extracted = labels[is_h5].dropna()

    total_rows = len(df)
    total_recordings = int(is_h5.sum())
    successful = len(extracted)
    failed_count = int(failed_recordings.sum())

    success_rate = (
        successful / total_recordings * 100
        if total_recordings > 0 else 0
    )

    print(f"Total CSV rows: {total_rows}")
    print(f"Actual HDF5 paths: {total_recordings}")
    print(f"Metadata rows skipped: {metadata_count}")
    print(f"Successfully extracted labels: {successful}")
    print(f"Failed recording labels: {failed_count}")
    print(f"Extraction success rate: {success_rate:.4f}%")
    print(f"Unique sign classes: {extracted.nunique()}")

    # --------------------------------------------------
    # TOP 20 SIGN CLASSES
    # --------------------------------------------------

    print("\nTop 20 sign classes:")

    for label, count in Counter(extracted).most_common(20):
        print(f"{label}: {count}")

    # --------------------------------------------------
    # FAILED RECORDING PATHS
    # --------------------------------------------------

    print("\nFailed recording paths:")

    if failed_count > 0:
        for path in df.loc[failed_recordings, column]:
            print(path)
    else:
        print("No failed recording extractions!")

    # --------------------------------------------------
    # METADATA ROWS
    # --------------------------------------------------

    print("\nMetadata rows:")

    if metadata_count > 0:
        print(
            df.loc[~is_h5, column]
            .to_string(index=False)
        )
    else:
        print("No metadata rows found.")

    # --------------------------------------------------
    # SAVE RESULTS
    # --------------------------------------------------

    result = df.copy()
    result["extracted_label"] = labels
    result["record_type"] = is_h5.map({
        True: "HDF5_RECORDING",
        False: "METADATA"
    })

    output_file = (
        MAPPING_DIR / f"{split_name.lower()}_labels.csv"
    )

    result.to_csv(output_file, index=False)

    print(f"\nResults saved to: {output_file}")

    return result


# ==================================================
# MAIN EXECUTION
# ==================================================

def main():

    print("\nISL DATASET MAPPING LABEL ANALYSIS")

    results = {}

    for split_name, (filename, column) in FILES.items():

        results[split_name] = analyse_mapping(
            split_name,
            filename,
            column
        )

    # --------------------------------------------------
    # TRAIN / TEST CLASS COMPARISON
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("TRAIN / TEST CLASS COMPARISON")
    print("=" * 60)

    train_df = results.get("TRAIN")
    test_df = results.get("TEST")

    if train_df is not None and test_df is not None:

        train_labels = set(
            train_df.loc[
                train_df["record_type"] == "HDF5_RECORDING",
                "extracted_label"
            ].dropna()
        )

        test_labels = set(
            test_df.loc[
                test_df["record_type"] == "HDF5_RECORDING",
                "extracted_label"
            ].dropna()
        )

        common_labels = train_labels.intersection(test_labels)

        print(f"Training classes: {len(train_labels)}")
        print(f"Testing classes: {len(test_labels)}")
        print(f"Common classes: {len(common_labels)}")
        print(f"Train-only classes: {len(train_labels - test_labels)}")
        print(f"Test-only classes: {len(test_labels - train_labels)}")

    print("\n" + "=" * 60)
    print("MAPPING LABEL ANALYSIS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
