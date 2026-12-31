
from pathlib import Path
import pandas as pd

MAPPING_DIR = Path("data/raw/isl_data/mapping")

files = [
    "PersonDependentTrain.csv",
    "PersonDependentTest.csv"
]

for filename in files:

    file_path = MAPPING_DIR / filename

    print("\n" + "=" * 60)
    print("FILE:", filename)
    print("=" * 60)

    if not file_path.exists():
        print("File not found:", file_path)
        continue

    df = pd.read_csv(file_path)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nTotal rows:", len(df))

    print("\nFirst 10 rows:")
    print(df.head(10).to_string(index=False))

    print("\nNon-null values per column:")
    print(df.count().to_string())

print("\nMAPPING INSPECTION COMPLETED")