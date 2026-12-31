
from pathlib import Path
import pandas as pd

MAPPING_DIR = Path("data/raw/isl_data/mapping")

FILES = {
    "TRAIN": ("PersonDependentTrain.csv", "fold_0"),
    "TEST": ("PersonDependentTest.csv", "fold_2")
}

for split, (filename, column) in FILES.items():

    print("\n" + "=" * 60)
    print(f"{split} FAILED ROW INSPECTION")
    print("=" * 60)

    path = MAPPING_DIR / filename
    df = pd.read_csv(path)

    print("\nCSV columns:")
    print(df.columns.tolist())

    print("\nFirst five rows:")
    print(df.head())

    # Inspect values that do not look like HDF5 paths
    invalid = df[
        ~df[column].astype(str).str.lower().str.endswith(".h5")
    ]

    print("\nRows not ending with .h5:")
    print(f"Count: {len(invalid)}")

    if len(invalid) > 0:
        print(invalid.to_string(index=True))

    # Display rows where fold_0 or fold_2 contains fold metadata
    fold_rows = df[
        df[column].astype(str).str.match(
            r"^fold_\d+$",
            case=False
        )
    ]

    print("\nFold metadata rows:")
    print(f"Count: {len(fold_rows)}")

    if len(fold_rows) > 0:
        print(fold_rows.to_string(index=True))

print("\nINSPECTION COMPLETED")
