
from pathlib import Path
import sys
import numpy as np

# Allow importing from the src folder
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from src.preprocessing import (
    load_h5,
    get_frame_mask,
    get_longest_valid_segment,
    preprocess_h5
)

SAMPLE_DIR = Path("data/raw/isl_data/sample")

print("\n========== BATCH PREPROCESSING VALIDATION ==========")

files = sorted(SAMPLE_DIR.glob("*.h5"))

if not files:
    print("No HDF5 files found!")
    raise SystemExit(1)

successful = 0
failed = 0

for file_path in files:

    print("\n----------------------------------------")
    print("File:", file_path.name)

    try:
        original = load_h5(file_path)
        mask = get_frame_mask(original)

        processed, original_mask, start, end = preprocess_h5(
            file_path,
            target_length=100
        )

        print("Original shape:", original.shape)
        print("Original valid frames:", int(mask.sum()))
        print("Missing frames:", int((~mask).sum()))

        print("Valid segment:", f"{start} to {end - 1}")
        print("Valid segment length:", end - start)

        print("Processed shape:", processed.shape)
        print("Data type:", processed.dtype)
        print("All finite:", np.isfinite(processed).all())

        successful += 1

    except Exception as error:
        print("ERROR:", error)
        failed += 1

print("\n========== FINAL SUMMARY ==========")
print("Total recordings:", len(files))
print("Successful:", successful)
print("Failed:", failed)

print("\nBATCH VALIDATION COMPLETED")
