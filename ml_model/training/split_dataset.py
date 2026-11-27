
import random
import shutil
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Original dataset location
RAW_DIR = BASE_DIR / "datasets" / "plantvillage" / "raw" / "PlantVillage"

# Destination directories
DATASET_DIR = BASE_DIR / "datasets" / "plantvillage"

TRAIN_DIR = DATASET_DIR / "train"
VAL_DIR = DATASET_DIR / "validation"
TEST_DIR = DATASET_DIR / "test"

# Split ratios
TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

# Supported image formats
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}

# Reproducible random splitting
random.seed(42)


def split_dataset():

    # Check source directory
    if not RAW_DIR.exists():
        raise FileNotFoundError(f"Dataset not found: {RAW_DIR}")

    # Prevent accidental overwriting
    for folder in [TRAIN_DIR, VAL_DIR, TEST_DIR]:
        if folder.exists() and any(folder.iterdir()):
            raise FileExistsError(
                f"{folder} is not empty. "
                "Please check it before running the script again."
            )

    # Create destination folders
    for folder in [TRAIN_DIR, VAL_DIR, TEST_DIR]:
        folder.mkdir(parents=True, exist_ok=True)

    # Get disease class folders
    class_folders = [
        folder for folder in RAW_DIR.iterdir()
        if folder.is_dir()
    ]

    if not class_folders:
        raise ValueError("No disease class folders found.")

    print(f"Found {len(class_folders)} disease classes")

    total_images = 0

    # Process each disease class
    for class_folder in class_folders:

        # Get image files
        images = [
            file for file in class_folder.iterdir()
            if file.is_file()
            and file.suffix.lower() in IMAGE_EXTENSIONS
        ]

        if len(images) < 3:
            print(f"Skipping {class_folder.name}: too few images")
            continue

        # Shuffle images
        random.shuffle(images)

        total = len(images)

        # Calculate split sizes
        train_count = int(total * TRAIN_RATIO)
        val_count = int(total * VAL_RATIO)

        # Divide images
        train_images = images[:train_count]
        val_images = images[train_count:train_count + val_count]
        test_images = images[train_count + val_count:]

        # Create class folders
        for destination in [TRAIN_DIR, VAL_DIR, TEST_DIR]:
            (destination / class_folder.name).mkdir(
                parents=True,
                exist_ok=True
            )

        # Copy training images
        for image in train_images:
            shutil.copy2(
                image,
                TRAIN_DIR / class_folder.name / image.name
            )

        # Copy validation images
        for image in val_images:
            shutil.copy2(
                image,
                VAL_DIR / class_folder.name / image.name
            )

        # Copy testing images
        for image in test_images:
            shutil.copy2(
                image,
                TEST_DIR / class_folder.name / image.name
            )

        total_images += total

        print(
            f"{class_folder.name}: "
            f"Total={total}, "
            f"Train={len(train_images)}, "
            f"Validation={len(val_images)}, "
            f"Test={len(test_images)}"
        )

    print("\nDataset splitting completed!")
    print(f"Total images processed: {total_images}")
    print(f"Training folder: {TRAIN_DIR}")
    print(f"Validation folder: {VAL_DIR}")
    print(f"Testing folder: {TEST_DIR}")


if __name__ == "__main__":
    split_dataset()
