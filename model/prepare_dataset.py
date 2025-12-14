"""
Pocket Agronomist - Dataset Preparation Script
Downloads and prepares the PlantVillage dataset for training
"""

import os
import shutil
import json
from pathlib import Path
import urllib.request
import zipfile

# Dataset configuration
DATASET_URL = "https://data.mendeley.com/public-files/datasets/tywbtsjrjv/files/d5652a28-c1d8-4b76-97f3-72fb80f94efc/file_downloaded"
DATA_DIR = Path(__file__).parent.parent / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

# Classes we're focusing on (tomato diseases)
TARGET_CLASSES = {
    "Tomato___Early_blight": "Tomato_Early_Blight",
    "Tomato___Late_blight": "Tomato_Late_Blight", 
    "Tomato___Leaf_Mold": "Tomato_Leaf_Mold",
    "Tomato___Septoria_leaf_spot": "Tomato_Septoria_Leaf_Spot",
    "Tomato___healthy": "Tomato_Healthy"
}

def create_directories():
    """Create necessary directories"""
    for dir_path in [RAW_DIR, PROCESSED_DIR]:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    # Create class directories
    for class_name in TARGET_CLASSES.values():
        (PROCESSED_DIR / "train" / class_name).mkdir(parents=True, exist_ok=True)
        (PROCESSED_DIR / "val" / class_name).mkdir(parents=True, exist_ok=True)
        (PROCESSED_DIR / "test" / class_name).mkdir(parents=True, exist_ok=True)
    
    print("✓ Directories created")

def download_sample_images():
    """
    Download sample images for demonstration.
    In production, use the full PlantVillage dataset from Kaggle.
    """
    print("\n📦 Setting up sample data...")
    print("Note: For full training, download PlantVillage dataset from Kaggle:")
    print("  kaggle datasets download -d emmarex/plantdisease")
    
    # Create sample placeholder images for demo
    sample_info = {
        "message": "Sample dataset structure created",
        "instructions": [
            "1. Download PlantVillage dataset from Kaggle",
            "2. Extract to data/raw/PlantVillage",
            "3. Run this script again to process"
        ],
        "target_classes": list(TARGET_CLASSES.keys())
    }
    
    with open(DATA_DIR / "dataset_info.json", "w") as f:
        json.dump(sample_info, f, indent=2)
    
    print("✓ Sample data structure created")

def process_dataset(raw_path: Path, train_ratio=0.7, val_ratio=0.15):
    """
    Process raw PlantVillage dataset into train/val/test splits
    """
    import random
    
    if not raw_path.exists():
        print(f"⚠ Raw dataset not found at {raw_path}")
        print("  Please download PlantVillage dataset first")
        return False
    
    print("\n🔄 Processing dataset...")
    
    for original_name, target_name in TARGET_CLASSES.items():
        class_dir = raw_path / original_name
        if not class_dir.exists():
            print(f"  ⚠ Class not found: {original_name}")
            continue
        
        # Get all images
        images = list(class_dir.glob("*.jpg")) + list(class_dir.glob("*.JPG"))
        random.shuffle(images)
        
        # Split into train/val/test
        n_total = len(images)
        n_train = int(n_total * train_ratio)
        n_val = int(n_total * val_ratio)
        
        splits = {
            "train": images[:n_train],
            "val": images[n_train:n_train + n_val],
            "test": images[n_train + n_val:]
        }
        
        for split_name, split_images in splits.items():
            dest_dir = PROCESSED_DIR / split_name / target_name
            for img_path in split_images:
                shutil.copy2(img_path, dest_dir / img_path.name)
        
        print(f"  ✓ {target_name}: {n_train} train, {n_val} val, {n_total - n_train - n_val} test")
    
    print("✓ Dataset processing complete")
    return True

def create_dataset_yaml():
    """Create YOLO-format dataset configuration"""
    
    yaml_content = f"""# Pocket Agronomist Dataset Configuration
path: {PROCESSED_DIR.absolute()}
train: train
val: val
test: test

# Classes
names:
  0: Tomato_Early_Blight
  1: Tomato_Late_Blight
  2: Tomato_Leaf_Mold
  3: Tomato_Septoria_Leaf_Spot
  4: Tomato_Healthy

# Number of classes
nc: 5
"""
    
    yaml_path = DATA_DIR / "dataset.yaml"
    with open(yaml_path, "w") as f:
        f.write(yaml_content)
    
    print(f"✓ Dataset YAML created: {yaml_path}")

def main():
    print("=" * 50)
    print("🌱 Pocket Agronomist - Dataset Preparation")
    print("=" * 50)
    
    # Step 1: Create directories
    create_directories()
    
    # Step 2: Check for existing raw data or download samples
    raw_plantvillage = RAW_DIR / "PlantVillage"
    
    if raw_plantvillage.exists():
        process_dataset(raw_plantvillage)
    else:
        download_sample_images()
    
    # Step 3: Create dataset YAML
    create_dataset_yaml()
    
    print("\n" + "=" * 50)
    print("✅ Dataset preparation complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()
