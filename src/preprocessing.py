
import h5py
import numpy as np
from pathlib import Path

EXPECTED_HANDS = 2
EXPECTED_LANDMARKS = 21
EXPECTED_COORDINATES = 3


def load_h5(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with h5py.File(file_path, "r") as h5_file:
        if "intermediate" not in h5_file:
            raise KeyError("'intermediate' dataset not found")

        data = h5_file["intermediate"][:]

    return data


def validate_landmarks(data):
    if not isinstance(data, np.ndarray):
        raise TypeError("Input must be a NumPy array")

    if data.ndim != 4:
        raise ValueError("Expected a 4-dimensional array")

    if data.shape[1:] != (
        EXPECTED_HANDS,
        EXPECTED_LANDMARKS,
        EXPECTED_COORDINATES
    ):
        raise ValueError(f"Unexpected shape: {data.shape}")

    if not np.isfinite(data).all():
        raise ValueError("NaN or infinite values detected")

    return True


def get_frame_mask(data):
    return np.any(data != 0, axis=(1, 2, 3))


def get_longest_valid_segment(data):
    mask = get_frame_mask(data)

    changes = np.diff(
        np.concatenate(([False], mask, [False])).astype(int)
    )

    starts = np.where(changes == 1)[0]
    ends = np.where(changes == -1)[0]

    if len(starts) == 0:
        raise ValueError("No valid frames found")

    lengths = ends - starts
    longest_index = np.argmax(lengths)

    start = starts[longest_index]
    end = ends[longest_index]

    return data[start:end], start, end


def resample_sequence(data, target_length=100):
    if target_length <= 0:
        raise ValueError("Target length must be positive")

    validate_landmarks(data)

    if len(data) == 0:
        raise ValueError("Empty sequence")

    if len(data) == 1:
        return np.repeat(
            data.astype(np.float32),
            target_length,
            axis=0
        )

    old_positions = np.linspace(0, 1, len(data))
    new_positions = np.linspace(0, 1, target_length)

    processed = np.zeros(
        (
            target_length,
            EXPECTED_HANDS,
            EXPECTED_LANDMARKS,
            EXPECTED_COORDINATES
        ),
        dtype=np.float32
    )

    for hand in range(EXPECTED_HANDS):
        for landmark in range(EXPECTED_LANDMARKS):
            for coordinate in range(EXPECTED_COORDINATES):
                processed[:, hand, landmark, coordinate] = np.interp(
                    new_positions,
                    old_positions,
                    data[:, hand, landmark, coordinate]
                )

    return processed


def preprocess_h5(file_path, target_length=100):
    data = load_h5(file_path)
    validate_landmarks(data)

    original_mask = get_frame_mask(data)

    valid_segment, start, end = get_longest_valid_segment(data)

    processed = resample_sequence(
        valid_segment,
        target_length
    )

    return processed, original_mask, start, end


if __name__ == "__main__":

    sample_file = Path(
        "data/raw/isl_data/sample/"
        "Absent__session106__clip014.h5"
    )

    processed, original_mask, start, end = preprocess_h5(
        sample_file,
        target_length=100
    )

    print("\n========== UPDATED PREPROCESSING TEST ==========")

    print("Original frames:", len(original_mask))
    print("Original valid frames:", original_mask.sum())

    print("Valid segment start:", start)
    print("Valid segment end:", end - 1)
    print("Valid segment length:", end - start)

    print("Processed shape:", processed.shape)
    print("Data type:", processed.dtype)
    print("All finite:", np.isfinite(processed).all())

    print("\nPREPROCESSING COMPLETED")
