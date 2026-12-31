
from pathlib import Path
import pandas as pd
from collections import Counter
import re

MAPPING_DIR = Path("data/raw/isl_data/mapping")

FILES = {
    "TRAIN": ("PersonDependentTrain.csv", "fold_0"),
    "TEST": ("PersonDependentTest.csv", "fold_2")
}

pattern = re.compile(
    r"([A-Za-z][A-Za-z0-9]*)__session"
)

for split_name, (filename, column) in FILES.items():

    df = pd.read_csv(MAPPING_DIR / filename)

    failed = []

    for path in df[column].dropna():

        path = str(path).strip()
        filename_only = path.replace("\\", "/").split("/")[-1]

        # Check both supported formats
        format_a = re.match(
            r"^([A-Za-z][A-Za-z0-9]*)__session",
            filename_only
        )

        format_b = re.match(
            r"^([A-Za-z][A-Za-z0-9]*)__\d+__",
            filename_only
        )

        if not format_a and not format_b:
            failed.append(filename_only)

    print("\n" + "=" * 60)
    print(split_name, "REMAINING FAILED PATHS")
    print("=" * 60)

    print("Failed paths:", len(failed))

    print("\nFirst 50 failed filenames:")

    for item in failed[:50]:
        print(item)

    print("\nMost common filename structures:")

    prefixes = Counter(
        item.split("__")[0] if "__" in item else item
        for item in failed
    )

    for prefix, count in prefixes.most_common(15):
        print(prefix, ":", count)

print("\nINSPECTION COMPLETED")
