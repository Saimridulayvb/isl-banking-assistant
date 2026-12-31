
import csv
import re
from pathlib import Path
from collections import Counter

DATA_DIR = Path("data/raw/isl_data/mapping")


def extract_label(file_path):
    filename = str(file_path).replace("\\", "/").split("/")[-1]

    # Format 1: Sign__session12__clip003.h5
    match = re.match(
        r"(.+?)__session\d+__clip\d+(?:_\d+)?\.h5$",
        filename,
        re.IGNORECASE
    )

    # Format 2: Sign__000003__identifier.h5
    if not match:
        match = re.match(
            r"(.+?)__\d+__.+\.h5$",
            filename,
            re.IGNORECASE
        )

    # Format 3: Sign__000001.h5
    if not match:
        match = re.match(
            r"(.+?)__\d+\.h5$",
            filename,
            re.IGNORECASE
        )

    # Format 4: I__clip023.h5
    if not match:
        match = re.match(
            r"(.+?)__clip\d+\.h5$",
            filename,
            re.IGNORECASE
        )

    if not match:
        return None

    label = match.group(1).strip("_ ")

    # Keep only the part after the last user identifier
    parts = re.split(r"user\d+_", label, flags=re.IGNORECASE)

    if len(parts) > 1:
        label = parts[-1]

    # Remove optional R2_ prefix
    label = re.sub(r"^R2_", "", label, flags=re.IGNORECASE)

    return label.strip("_ ")


def analyse_dataset(filename):
    labels = Counter()
    skipped = []

    with open(DATA_DIR / filename, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row_number, row in enumerate(reader, start=2):
            if not row or not row[0].strip():
                skipped.append((row_number, row))
                continue

            value = row[0].strip()

            # Ignore fold marker rows
            if re.fullmatch(r"fold_\d+", value, re.IGNORECASE):
                continue

            label = extract_label(value)

            if label:
                labels[label] += 1
            else:
                skipped.append((row_number, row))

    return labels, skipped


train, train_skipped = analyse_dataset("PersonDependentTrain.csv")
test, test_skipped = analyse_dataset("PersonDependentTest.csv")

common = set(train) & set(test)

print("\n========== NORMALISED DATASET ANALYSIS ==========")

print("\nTRAINING CLASSES:", len(train))
print("TESTING CLASSES:", len(test))
print("COMMON CLASSES:", len(common))
print("TRAIN ONLY:", len(set(train) - set(test)))
print("TEST ONLY:", len(set(test) - set(train)))

print("\nTRAINING TOTAL:", sum(train.values()))
print("TESTING TOTAL:", sum(test.values()))

print("\nTRAINING SKIPPED:", len(train_skipped))
print("TESTING SKIPPED:", len(test_skipped))

print("\nFIRST 20 TRAINING LABELS:")
for label, count in train.most_common(20):
    print(label, count)

print("\nFIRST 20 TESTING LABELS:")
for label, count in test.most_common(20):
    print(label, count)

print("\n========== ANALYSIS COMPLETE ==========")
