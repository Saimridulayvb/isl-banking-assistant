
from pathlib import Path
import numpy as np
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from src.preprocessing import load_h5

SAMPLE_DIR = Path("data/raw/isl_data/sample")

print("\n========== HAND DETECTION ANALYSIS ==========")

for file_path in sorted(SAMPLE_DIR.glob("*.h5")):

    data = load_h5(file_path)

    print(f"\nFile: {file_path.name}")

    for hand in range(2):

        # Check whether each frame contains
        # at least one non-zero landmark value.
        hand_mask = np.any(
            data[:, hand, :, :] != 0,
            axis=(1, 2)
        )

        print(
            f"Hand slot {hand + 1}: "
            f"{hand_mask.sum()} detected frames "
            f"out of {len(hand_mask)}"
        )

print("\n========== ANALYSIS COMPLETED ==========")
