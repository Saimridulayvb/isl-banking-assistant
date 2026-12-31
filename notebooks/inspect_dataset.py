
import csv
import re
from pathlib import Path
from collections import Counter

DATA_DIR = Path("data/raw/isl_data/mapping")

files = [
    "PersonDependentTrain.csv",
    "PersonDependentTest.csv"
]

for filename in files:
    file_path = DATA_DIR / filename

    labels = Counter()
    users = set()

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            path = row[reader.fieldnames[0]]

            # Extract sign label from filename
            match = re.search(
                r"([A-Za-z][A-Za-z0-9]*)__session\d+__clip\d+\.h5$",
                path
            )

            if match:
                labels[match.group(1)] += 1

            # Extract signer ID
            user_match = re.search(r"ISL_DATA_(USER\d+)", path)

            if user_match:
                users.add(user_match.group(1))

    print("\n" + "=" * 50)
    print(filename)
    print("=" * 50)

    print("Total sign classes:", len(labels))
    print("Total signers found:", len(users))

    print("\nFirst 20 sign labels:")
    for label, count in labels.most_common(20):
        print(f"{label}: {count} samples")

    print("\nSigners:", sorted(users))
    