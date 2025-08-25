import os
from pathlib import Path
import shutil

# Path to your flat Oxford17 dataset
dataset_path = Path("datasets/oxford17flower")
if not dataset_path.exists():
    raise FileNotFoundError(f"{dataset_path} not found!")

# Oxford 17 categories in order
categories = [
    'Daffodil', 'Snowdrop', 'LilyValley', 'Bluebell', 'Crocus',
    'Iris', 'Tigerlily', 'Tulip', 'Fritillary', 'Sunflower',
    'Daisy', 'ColtsFoot', 'Dandelion', 'Cowslip', 'Buttercup',
    'Windflower', 'Pansy'
]

# Create subfolders for each class if not exists
for cat in categories:
    cat_path = dataset_path / cat
    cat_path.mkdir(exist_ok=True)

# Move images to corresponding class folders
for img_path in sorted(dataset_path.glob("image_*.jpg")):
    try:
        # Extract image number
        num = int(img_path.stem.split("_")[1])
        class_idx = (num - 1) // 80  # 80 images per class
        class_name = categories[class_idx]
        dest_path = dataset_path / class_name / img_path.name
        shutil.move(str(img_path), str(dest_path))
    except Exception as e:
        print(f"Skipping {img_path.name}: {e}")

print("✅ Dataset reorganized into 17 class subfolders.")
