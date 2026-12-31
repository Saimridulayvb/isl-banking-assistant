
from pathlib import Path
import numpy as np
import sys

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from src.preprocessing import load_h5

SAMPLE_DIR = Path("data/raw/isl_data/sample")

print("\n========== LANDMARK COMPLETENESS ANALYSIS ==========")

for file_path in sorted(SAMPLE_DIR.glob("*.h5")):

    data = load_h5(file_path)

    print(f"\nFile: {file_path.name}")

    for hand in range(2):

        # A landmark is considered present if at least
        # one of its three coordinates is non-zero.
        landmark_mask = np.any(
            data[:, hand, :, :] != 0,
            axis=2
        )

        # Count detected landmarks per frame.
        landmarks_per_frame = landmark_mask.sum(axis=1)

        detected_frames = landmarks_per_frame > 0

        if detected_frames.any():
            average = landmarks_per_frame[detected_frames].mean()
            minimum = landmarks_per_frame[detected_frames].min()
            maximum = landmarks_per_frame[detected_frames].max()

            print(f"\nHand slot {hand + 1}:")
            print("Detected frames:", int(detected_frames.sum()))
            print("Average landmarks per detected frame:", round(float(average), 2))
            print("Minimum landmarks:", int(minimum))
            print("Maximum landmarks:", int(maximum))

        else:
            print(f"\nHand slot {hand + 1}: No detected landmarks")

print("\n========== ANALYSIS COMPLETED ==========")
