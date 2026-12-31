
from pathlib import Path
import numpy as np
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from src.preprocessing import load_h5, get_frame_mask

SAMPLE_DIR = Path("data/raw/isl_data/sample")

print("\n========== ALL SEGMENT ANALYSIS ==========")

for file_path in sorted(SAMPLE_DIR.glob("*.h5")):

    data = load_h5(file_path)
    mask = get_frame_mask(data)

    changes = np.diff(
        np.concatenate(([False], mask, [False])).astype(int)
    )

    starts = np.where(changes == 1)[0]
    ends = np.where(changes == -1)[0]

    print(f"\nFile: {file_path.name}")
    print("Total valid frames:", int(mask.sum()))
    print("Number of valid segments:", len(starts))

    for start, end in zip(starts, ends):
        print(
            f"  Frames {start} to {end - 1} "
            f"({end - start} frames)"
        )

print("\n========== ANALYSIS COMPLETED ==========")
