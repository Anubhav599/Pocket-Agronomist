# 🌱 Pocket Agronomist

**AI-Powered Crop Disease Detection | Edge AI | Offline-First**

An offline-first mobile solution using lightweight Computer Vision (Edge AI) to detect crop diseases in real-time and provide actionable, localized remedies.

![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Model Size](https://img.shields.io/badge/model%20size-%3C20MB-orange)

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 📵 **Offline Inference** | AI model runs locally - no internet required |
| ⚡ **Fast Detection** | Results in < 2 seconds on mid-range phones |
| 🎯 **Severity Grading** | Classifies as Low / Medium / Critical |
| 🌍 **Multilingual** | English & Hindi support with audio |
| 📍 **Geo-Hotspots** | Tracks disease outbreaks for heat maps |

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd c:\Users\infinix\Downloads\ML_Project
pip install -r requirements.txt
```

### 2. Prepare Dataset (Optional - for training)

```bash
# Download PlantVillage dataset from Kaggle
kaggle datasets download -d emmarex/plantdisease

# Extract and prepare
python model/prepare_dataset.py
```

### 3. Run Web Demo

```bash
streamlit run demo/app.py
```

### 4. Train Model (Optional)

```bash
python model/train_model.py
```

## 📁 Project Structure

```
ML_Project/
├── model/
│   ├── disease_labels.json    # Disease classes with translations
│   ├── prepare_dataset.py     # Dataset preparation script
│   ├── train_model.py         # YOLOv8 training script
│   └── trained/               # Exported models (after training)
├── demo/
│   ├── app.py                 # Streamlit web demo
│   ├── inference.py           # Edge inference engine
│   └── geo_tracker.py         # Location tracking & sync
├── data/
│   ├── raw/                   # Raw PlantVillage dataset
│   └── processed/             # Train/val/test splits
└── requirements.txt
```

## 🦠 Supported Diseases

Currently detecting **Tomato diseases**:

| Disease | Severity Levels |
|---------|-----------------|
| Early Blight | Low / Medium / Critical |
| Late Blight | Low / Medium / Critical |
| Leaf Mold | Low / Medium / Critical |
| Septoria Leaf Spot | Low / Medium / Critical |
| Healthy | None |

## 📊 Model Specifications

| Metric | Value |
|--------|-------|
| Architecture | YOLOv8 Nano Classification |
| Input Size | 224 × 224 × 3 |
| Model Size | < 20 MB (INT8 quantized) |
| Inference Time | < 2 seconds |
| Accuracy Target | > 90% mAP |

## 🌐 Multilingual Support

Remedies and descriptions available in:
- 🇬🇧 English
- 🇮🇳 हिंदी (Hindi)

## 📍 Geo-Hotspot Feature

- Detections are tagged with GPS coordinates (when permission granted)
- Data stored locally in SQLite database
- Syncs to create disease outbreak heat maps when connectivity is restored
- Privacy-first: data stays on device until user chooses to sync

## 🛠️ Development

### Adding New Languages

Edit `model/disease_labels.json` and add translations:

```json
{
  "translations": {
    "ta": {
      "disease_name": "தமிழ் பெயர்",
      "remedies": { ... }
    }
  }
}
```

### Adding New Crops

1. Add class definitions to `disease_labels.json`
2. Retrain model with new dataset
3. Export to TFLite format

## 📱 Mobile Deployment

The trained TFLite model can be deployed to:
- Android (TensorFlow Lite)
- iOS (Core ML - export separately)
- React Native (via `react-native-tflite`)

## 📄 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- [PlantVillage Dataset](https://www.kaggle.com/datasets/emmarex/plantdisease)
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [TensorFlow Lite](https://www.tensorflow.org/lite)
