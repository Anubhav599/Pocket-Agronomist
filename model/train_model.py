"""
Pocket Agronomist - Model Training Script
Trains YOLOv8 nano model for crop disease detection with severity classification
"""

import os
import json
from pathlib import Path
from ultralytics import YOLO
import torch

# Configuration
MODEL_DIR = Path(__file__).parent
DATA_DIR = MODEL_DIR.parent / "data"
OUTPUT_DIR = MODEL_DIR / "trained"

# Training hyperparameters
CONFIG = {
    "model": "yolov8n-cls.pt",  # YOLOv8 nano classification
    "epochs": 50,
    "imgsz": 224,
    "batch": 32,
    "patience": 10,
    "device": "0" if torch.cuda.is_available() else "cpu",
    "workers": 4,
    "project": str(OUTPUT_DIR),
    "name": "pocket_agronomist"
}

def check_data():
    """Verify dataset is ready for training"""
    train_dir = DATA_DIR / "processed" / "train"
    
    if not train_dir.exists():
        print("❌ Training data not found!")
        print("   Run prepare_dataset.py first")
        return False
    
    # Count images per class
    class_counts = {}
    for class_dir in train_dir.iterdir():
        if class_dir.is_dir():
            count = len(list(class_dir.glob("*.jpg"))) + len(list(class_dir.glob("*.JPG")))
            class_counts[class_dir.name] = count
    
    if not class_counts:
        print("❌ No training images found!")
        return False
    
    print("📊 Training data summary:")
    for class_name, count in class_counts.items():
        print(f"   {class_name}: {count} images")
    
    return True

def train_model():
    """Train the YOLOv8 classification model"""
    
    print("\n" + "=" * 50)
    print("🚀 Starting Model Training")
    print("=" * 50)
    
    # Check data
    if not check_data():
        return None
    
    # Load pretrained model
    print(f"\n📥 Loading pretrained model: {CONFIG['model']}")
    model = YOLO(CONFIG['model'])
    
    # Train
    print(f"\n🏋️ Training on {'GPU' if CONFIG['device'] == '0' else 'CPU'}")
    print(f"   Epochs: {CONFIG['epochs']}")
    print(f"   Image size: {CONFIG['imgsz']}")
    print(f"   Batch size: {CONFIG['batch']}")
    
    data_path = DATA_DIR / "processed"
    
    results = model.train(
        data=str(data_path),
        epochs=CONFIG['epochs'],
        imgsz=CONFIG['imgsz'],
        batch=CONFIG['batch'],
        patience=CONFIG['patience'],
        device=CONFIG['device'],
        workers=CONFIG['workers'],
        project=CONFIG['project'],
        name=CONFIG['name'],
        exist_ok=True,
        pretrained=True,
        optimizer='AdamW',
        lr0=0.001,
        lrf=0.01,
        augment=True,
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=15,
        translate=0.1,
        scale=0.5,
        flipud=0.5,
        fliplr=0.5,
        mosaic=0.0,  # Disabled for classification
        mixup=0.1
    )
    
    print("\n✅ Training complete!")
    return model

def evaluate_model(model):
    """Evaluate model performance"""
    
    print("\n" + "=" * 50)
    print("📈 Evaluating Model")
    print("=" * 50)
    
    # Validate on test set
    test_path = DATA_DIR / "processed" / "test"
    
    if test_path.exists():
        metrics = model.val(data=str(DATA_DIR / "processed"))
        print(f"\n📊 Test Results:")
        print(f"   Top-1 Accuracy: {metrics.top1:.2%}")
        print(f"   Top-5 Accuracy: {metrics.top5:.2%}")
        return metrics
    else:
        print("⚠ Test set not found, skipping evaluation")
        return None

def export_model(model):
    """Export model to TFLite format"""
    
    print("\n" + "=" * 50)
    print("📦 Exporting Model")
    print("=" * 50)
    
    output_path = OUTPUT_DIR / "pocket_agronomist"
    
    # Export to TFLite with INT8 quantization
    print("\n🔄 Exporting to TensorFlow Lite (INT8)...")
    
    try:
        model.export(
            format='tflite',
            imgsz=224,
            int8=True,
            data=str(DATA_DIR / "processed")
        )
        
        # Check model size
        tflite_path = output_path / "weights" / "best_int8.tflite"
        if tflite_path.exists():
            size_mb = tflite_path.stat().st_size / (1024 * 1024)
            print(f"\n✅ TFLite model exported!")
            print(f"   Path: {tflite_path}")
            print(f"   Size: {size_mb:.2f} MB")
            
            if size_mb < 20:
                print("   ✓ Size requirement met (<20MB)")
            else:
                print("   ⚠ Model exceeds 20MB target")
        
    except Exception as e:
        print(f"⚠ TFLite export failed: {e}")
        print("  Falling back to ONNX export...")
        
        # Fallback to ONNX
        model.export(format='onnx', imgsz=224, simplify=True)
        print("✅ ONNX model exported")

def create_model_info():
    """Create model metadata file"""
    
    model_info = {
        "name": "Pocket Agronomist Disease Detector",
        "version": "1.0.0",
        "input_size": [224, 224, 3],
        "classes": [
            "Tomato_Early_Blight",
            "Tomato_Late_Blight", 
            "Tomato_Leaf_Mold",
            "Tomato_Septoria_Leaf_Spot",
            "Tomato_Healthy"
        ],
        "severity_thresholds": {
            "Low": [0.3, 0.6],
            "Medium": [0.6, 0.85],
            "Critical": [0.85, 1.0]
        },
        "preprocessing": {
            "normalize": True,
            "mean": [0.485, 0.456, 0.406],
            "std": [0.229, 0.224, 0.225]
        }
    }
    
    output_path = OUTPUT_DIR / "pocket_agronomist" / "model_info.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w") as f:
        json.dump(model_info, f, indent=2)
    
    print(f"\n✅ Model info saved: {output_path}")

def main():
    print("=" * 50)
    print("🌱 Pocket Agronomist - Model Training")
    print("=" * 50)
    
    # Check GPU availability
    if torch.cuda.is_available():
        print(f"🎮 GPU detected: {torch.cuda.get_device_name(0)}")
    else:
        print("💻 Training on CPU (slower)")
    
    # Train model
    model = train_model()
    
    if model:
        # Evaluate
        evaluate_model(model)
        
        # Export
        export_model(model)
        
        # Create model info
        create_model_info()
        
        print("\n" + "=" * 50)
        print("🎉 All steps complete!")
        print("=" * 50)

if __name__ == "__main__":
    main()
