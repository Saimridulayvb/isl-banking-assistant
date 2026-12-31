
from pathlib import Path
import csv
import h5py
import numpy as np

SAMPLE_DIR = Path("data/raw/isl_data/sample")
OUTPUT_FILE = Path("data/raw/isl_data/sample_inventory.csv")

records = []

print("\n========== DATASET INVENTORY ==========")

for file_path in sorted(SAMPLE_DIR.glob("*.h5")):

    label = file_path.name.split("__")[0]

    with h5py.File(file_path, "r") as h5_file:
        data = h5_file["intermediate"][:]

    frame_mask = np.any(data != 0, axis=(1, 2, 3))

    changes = np.diff(
        np.concatenate(([False], frame_mask, [False])).astype(int)
    )

    starts = np.where(changes == 1)[0]
    ends = np.where(changes == -1)[0]

    segment_lengths = ends - starts

    records.append({
        "filename": file_path.name,
        "label": label,
        "total_frames": len(data),
        "valid_frames": int(frame_mask.sum()),
        "missing_frames": int((~frame_mask).sum()),
        "valid_segments": len(starts),
        "longest_segment": (
            int(segment_lengths.max())
            if len(segment_lengths) else 0
        ),
        "shape": str(data.shape),
        "dtype": str(data.dtype)
    })

    print(
        f"{file_path.name}: "
        f"Label={label}, "
        f"Frames={len(data)}, "
        f"Valid={frame_mask.sum()}, "
        f"Segments={len(starts)}"
    )

if not records:
    raise SystemExit("No HDF5 recordings found.")

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csv_file:

    writer = csv.DictWriter(
        csv_file,
        fieldnames=records[0].keys()
    )

    writer.writeheader()
    writer.writerows(records)

print("\nTotal recordings:", len(records))
print("Labels:", sorted(set(row["label"] for row in records)))
print("Inventory saved to:", OUTPUT_FILE)

print("\nDATASET INVENTORY COMPLETED")
