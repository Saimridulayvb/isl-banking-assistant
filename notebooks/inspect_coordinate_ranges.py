
from pathlib import Path
import numpy as np
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from src.preprocessing import load_h5

SAMPLE_DIR = Path("data/raw/isl_data/sample")

print("\n========== COORDINATE RANGE ANALYSIS ==========")

for file_path in sorted(SAMPLE_DIR.glob("*.h5")):

    data = load_h5(file_path)

    # Select non-zero landmark coordinate values.
    valid_values = data[data != 0]

    print(f"\nFile: {file_path.name}")

    if valid_values.size == 0:
        print("No non-zero coordinates found.")
        continue

    print("Minimum:", round(float(valid_values.min()), 5))
    print("Maximum:", round(float(valid_values.max()), 5))
    print("Mean:", round(float(valid_values.mean()), 5))
    print("Standard deviation:", round(float(valid_values.std()), 5))

    for coordinate, name in enumerate(["X", "Y", "Z"]):

        values = data[:, :, :, coordinate]
        values = values[values != 0]

        if values.size:
            print(
                f"{name}: min={values.min():.5f}, "
                f"max={values.max():.5f}"
            )

print("\n========== ANALYSIS COMPLETED ==========")

