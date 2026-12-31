
import h5py
from pathlib import Path

# Project dataset directory
DATA_DIR = Path("data/raw/isl_data")

# Sample HDF5 file
SAMPLE_FILE = (
    DATA_DIR
    / "sample"
    / "Absent__session106__clip014.h5"
)


def find_recording():
    """
    Locate the downloaded sample HDF5 file.
    """

    if SAMPLE_FILE.exists():
        print("Sample recording found!")
        return SAMPLE_FILE

    print("\nERROR: Sample HDF5 file not found.")
    print("Expected location:", SAMPLE_FILE.resolve())

    return None


def inspect_h5(file_path):
    """
    Inspect the internal structure of an HDF5 file.
    """

    print("\n" + "=" * 55)
    print("          HDF5 FILE INSPECTION")
    print("=" * 55)

    print("\nFile path:", file_path)
    print("File size:", round(file_path.stat().st_size / 1024, 2), "KB")

    try:
        with h5py.File(file_path, "r") as h5_file:

            print("\nROOT KEYS:")

            if len(h5_file.keys()) == 0:
                print("No root keys found.")

            for key in h5_file.keys():
                print("-", key)

            print("\nDATASET AND GROUP DETAILS:")

            def inspect_item(name, item):

                if isinstance(item, h5py.Dataset):

                    print("\nDataset name:", name)
                    print("Shape:", item.shape)
                    print("Data type:", item.dtype)
                    print("Dimensions:", item.ndim)
                    print("Number of elements:", item.size)

                    if item.size > 0:
                        print("Sample values:")
                        print(item[()] if item.size <= 10 else item[0])

                elif isinstance(item, h5py.Group):

                    print("\nGroup name:", name)
                    print("Number of items:", len(item))

            h5_file.visititems(inspect_item)

            print("\nTOTAL ROOT ITEMS:", len(h5_file.keys()))

    except OSError as error:
        print("\nERROR: Unable to read HDF5 file.")
        print(error)
        return

    print("\n" + "=" * 55)
    print("       HDF5 INSPECTION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":

    recording = find_recording()

    if recording:
        inspect_h5(recording)
