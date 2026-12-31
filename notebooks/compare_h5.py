
import h5py
import numpy as np
from pathlib import Path

DATA_DIR = Path("data/raw/isl_data/sample")

FILES = [
    "Absent__session106__clip014.h5",
    "Absent__session117__clip014.h5"
]


def analyse_recording(filename):

    file_path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print("RECORDING:", filename)
    print("=" * 60)

    if not file_path.exists():
        print("File not found:", file_path)
        return

    with h5py.File(file_path, "r") as file:
        data = file["intermediate"][:]

    print("\nDATA INFORMATION")
    print("Shape:", data.shape)
    print("Data type:", data.dtype)

    # Validate numerical values
    print("\nVALUE VALIDATION")
    print("NaN:", np.isnan(data).sum())
    print("Infinite:", np.isinf(data).sum())

    # Frame detection
    frame_valid = np.any(data != 0, axis=(1, 2, 3))

    print("\nFRAME ANALYSIS")
    print("Total frames:", len(data))
    print("Valid frames:", frame_valid.sum())
    print("Zero frames:", (~frame_valid).sum())
    print(
        "Valid frame percentage:",
        round(frame_valid.mean() * 100, 2), "%"
    )

    # Individual hand detection
    print("\nHAND ANALYSIS")

    for hand_index in range(data.shape[1]):

        hand_data = data[:, hand_index, :, :]

        hand_valid = np.any(hand_data != 0, axis=(1, 2))

        print(f"Hand slot {hand_index + 1}:")
        print("Valid frames:", hand_valid.sum())
        print("Zero frames:", (~hand_valid).sum())

    # Coordinate statistics
    valid_values = data[data != 0]

    print("\nCOORDINATE ANALYSIS")

    if valid_values.size > 0:
        print("Minimum:", valid_values.min())
        print("Maximum:", valid_values.max())
        print("Mean:", valid_values.mean())
        print("Standard deviation:", valid_values.std())

    return {
        "filename": filename,
        "shape": data.shape,
        "valid_frames": int(frame_valid.sum()),
        "total_frames": len(data),
        "valid_percentage": round(frame_valid.mean() * 100, 2)
    }


if __name__ == "__main__":

    results = []

    for filename in FILES:
        result = analyse_recording(filename)

        if result:
            results.append(result)

    print("\n" + "=" * 60)
    print("RECORDING COMPARISON SUMMARY")
    print("=" * 60)

    for result in results:
        print("\nFile:", result["filename"])
        print("Shape:", result["shape"])
        print(
            "Valid frames:",
            result["valid_frames"],
            "/",
            result["total_frames"]
        )
        print("Valid percentage:", result["valid_percentage"], "%")

    print("\nCOMPARISON COMPLETE")
