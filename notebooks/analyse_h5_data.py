
import h5py
import numpy as np
from pathlib import Path

FILE_PATH = Path(
    "data/raw/isl_data/sample/"
    "Absent__session106__clip014.h5"
)

print("\n========== LANDMARK DATA QUALITY ANALYSIS ==========")

if not FILE_PATH.exists():
    raise FileNotFoundError(f"File not found: {FILE_PATH}")

with h5py.File(FILE_PATH, "r") as file:

    data = file["intermediate"][:]

print("\nDATA INFORMATION")
print("Shape:", data.shape)
print("Data type:", data.dtype)
print("Total values:", data.size)

# Check invalid values
print("\nVALUE VALIDATION")
print("NaN values:", np.isnan(data).sum())
print("Infinite values:", np.isinf(data).sum())

# Frame-level detection
frame_valid = np.any(data != 0, axis=(1, 2, 3))

print("\nFRAME ANALYSIS")
print("Total frames:", len(data))
print("Frames containing non-zero values:", frame_valid.sum())
print("Frames containing only zeros:", (~frame_valid).sum())

# Hand-level detection
print("\nHAND ANALYSIS")

for hand_index in range(data.shape[1]):

    hand_data = data[:, hand_index, :, :]

    hand_valid = np.any(hand_data != 0, axis=(1, 2))

    print(f"\nHand slot {hand_index + 1}")
    print("Frames with non-zero landmarks:", hand_valid.sum())
    print("Frames with zero landmarks:", (~hand_valid).sum())

# Coordinate analysis
valid_values = data[data != 0]

print("\nCOORDINATE ANALYSIS")

if valid_values.size > 0:
    print("Minimum non-zero value:", valid_values.min())
    print("Maximum non-zero value:", valid_values.max())
    print("Mean non-zero value:", valid_values.mean())
    print("Standard deviation:", valid_values.std())
else:
    print("No non-zero coordinate values found.")

# Display one frame containing landmarks
valid_indices = np.where(frame_valid)[0]

print("\nSAMPLE FRAME")

if len(valid_indices) > 0:
    frame_index = valid_indices[0]

    print("First non-zero frame index:", frame_index)
    print(data[frame_index])
else:
    print("No valid landmark frames found.")

print("\n========== ANALYSIS COMPLETE ==========")
