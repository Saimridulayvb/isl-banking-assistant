import h5py
import numpy as np
from pathlib import Path

file_path = Path(
    "data/raw/isl_data/sample/"
    "Absent__session106__clip014.h5"
)

with h5py.File(file_path, "r") as h5_file:
    data = h5_file["intermediate"][:]

# A frame is considered valid if it contains
# at least one non-zero landmark value.
frame_mask = np.any(data != 0, axis=(1, 2, 3))

print("\n========== FRAME PATTERN ANALYSIS ==========")

print("Total frames:", len(frame_mask))
print("Valid frames:", frame_mask.sum())
print("Missing frames:", (~frame_mask).sum())

print("\nFrame-by-frame detection pattern:")
print("1 = valid, 0 = missing")

print("".join("1" if value else "0" for value in frame_mask))

# Find consecutive valid/missing regions
changes = np.diff(
    np.concatenate(([False], frame_mask, [False])).astype(int)
)

starts = np.where(changes == 1)[0]
ends = np.where(changes == -1)[0]

print("\nConsecutive valid-frame segments:")

for start, end in zip(starts, ends):
    print(f"Frames {start} to {end - 1} ({end - start} frames)")

print("\n============================================")