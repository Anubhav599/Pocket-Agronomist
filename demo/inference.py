"""
Pocket Agronomist - Inference Engine
Handles model loading and prediction with severity classification
"""

import json
import numpy as np
from pathlib import Path
from PIL import Image
from typing import Dict, Tuple, Optional

# Try to import TensorFlow Lite
try:
    import tflite_runtime.interpreter as tflite
    TFLITE_AVAILABLE = True
except ImportError:
    try:
        import tensorflow.lite as tflite
        TFLITE_AVAILABLE = True
    except ImportError:
        TFLITE_AVAILABLE = False

# Fallback to ONNX if TFLite not available
try:
    import onnxruntime as ort
    ONNX_AVAILABLE = True
except ImportError:
    ONNX_AVAILABLE = False


class DiseaseDetector:
    """
    Edge AI inference engine for crop disease detection
    Supports TFLite and ONNX runtimes for maximum compatibility
    """
    
    def __init__(self, model_path: str = None, labels_path: str = None):
        self.model_dir = Path(__file__).parent.parent / "model"
        
        # Load disease labels
        if labels_path:
            self.labels_path = Path(labels_path)
        else:
            self.labels_path = self.model_dir / "disease_labels.json"
        
        self._load_labels()
        
        # Load model
        self.model_path = model_path
        self.interpreter = None
        self.session = None
        self._load_model()
        
        # Image preprocessing config
        self.input_size = (224, 224)
        self.mean = np.array([0.485, 0.456, 0.406])
        self.std = np.array([0.229, 0.224, 0.225])
        
        # Severity thresholds
        self.severity_thresholds = {
            "Low": (0.3, 0.6),
            "Medium": (0.6, 0.85),
            "Critical": (0.85, 1.0)
        }
    
    def _load_labels(self):
        """Load disease labels and translations"""
        if self.labels_path.exists():
            with open(self.labels_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.classes = data['classes']
                self.supported_languages = data.get('supported_languages', ['en'])
                self.default_language = data.get('default_language', 'en')
        else:
            # Fallback to basic labels
            self.classes = [
                {"id": 0, "name": "Tomato_Early_Blight"},
                {"id": 1, "name": "Tomato_Late_Blight"},
                {"id": 2, "name": "Tomato_Leaf_Mold"},
                {"id": 3, "name": "Tomato_Septoria_Leaf_Spot"},
                {"id": 4, "name": "Tomato_Healthy"}
            ]
            self.supported_languages = ['en']
            self.default_language = 'en'
    
    def _load_model(self):
        """Load inference model (TFLite or ONNX)"""
        trained_dir = self.model_dir / "trained" / "pocket_agronomist" / "weights"
        
        # Try TFLite first
        if TFLITE_AVAILABLE:
            tflite_path = trained_dir / "best_int8.tflite"
            if tflite_path.exists():
                self.interpreter = tflite.Interpreter(model_path=str(tflite_path))
                self.interpreter.allocate_tensors()
                self.input_details = self.interpreter.get_input_details()
                self.output_details = self.interpreter.get_output_details()
                print(f"[OK] Loaded TFLite model: {tflite_path}")
                return
        
        # Try ONNX fallback
        if ONNX_AVAILABLE:
            onnx_path = trained_dir / "best.onnx"
            if onnx_path.exists():
                self.session = ort.InferenceSession(str(onnx_path))
                print(f"[OK] Loaded ONNX model: {onnx_path}")
                return
        
        print("[!] No trained model found. Running in demo mode.")
        print(f"  Expected path: {trained_dir}")
    
    def preprocess(self, image: Image.Image) -> np.ndarray:
        """Preprocess image for model input"""
        # Resize
        image = image.resize(self.input_size, Image.BILINEAR)
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert to numpy array and normalize
        img_array = np.array(image, dtype=np.float32) / 255.0
        
        # Apply ImageNet normalization
        img_array = (img_array - self.mean) / self.std
        
        # Add batch dimension and convert to correct format
        img_array = np.expand_dims(img_array, axis=0).astype(np.float32)
        
        return img_array
    
    def predict(self, image: Image.Image) -> Dict:
        """
        Run inference on an image
        
        Returns:
            Dict with disease class, confidence, severity, and remedies
        """
        # Preprocess
        input_data = self.preprocess(image)
        
        # Run inference
        if self.interpreter:
            # TFLite inference
            self.interpreter.set_tensor(self.input_details[0]['index'], input_data)
            self.interpreter.invoke()
            output = self.interpreter.get_tensor(self.output_details[0]['index'])
        elif self.session:
            # ONNX inference
            input_name = self.session.get_inputs()[0].name
            output = self.session.run(None, {input_name: input_data})[0]
        else:
            # Demo mode - return simulated prediction
            return self._demo_prediction()
        
        # Process output
        probabilities = self._softmax(output[0])
        class_idx = int(np.argmax(probabilities))
        confidence = float(probabilities[class_idx])
        
        return self._build_result(class_idx, confidence)
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Apply softmax to logits"""
        exp_x = np.exp(x - np.max(x))
        return exp_x / exp_x.sum()
    
    def _get_severity(self, confidence: float, class_name: str) -> str:
        """Determine severity level based on confidence and disease type"""
        # Healthy plants don't have severity
        if "Healthy" in class_name:
            return "None"
        
        for severity, (low, high) in self.severity_thresholds.items():
            if low <= confidence < high:
                return severity
        
        return "Critical" if confidence >= 0.85 else "Low"
    
    def _build_result(self, class_idx: int, confidence: float, language: str = None) -> Dict:
        """Build prediction result with all metadata"""
        if language is None:
            language = self.default_language
        
        class_info = self.classes[class_idx]
        class_name = class_info['name']
        severity = self._get_severity(confidence, class_name)
        
        # Get translations if available
        translations = class_info.get('translations', {})
        lang_data = translations.get(language, translations.get('en', {}))
        
        result = {
            "class_id": class_idx,
            "class_name": class_name,
            "confidence": round(confidence * 100, 1),
            "severity": severity,
            "disease_name": lang_data.get('disease_name', class_name.replace('_', ' ')),
            "description": lang_data.get('description', ''),
            "remedy": lang_data.get('remedies', {}).get(severity, ''),
            "language": language,
            "crop": class_info.get('crop', 'Unknown')
        }
        
        return result
    
    def _demo_prediction(self) -> Dict:
        """Generate demo prediction when no model is loaded"""
        import random
        
        # Random class for demo
        class_idx = random.randint(0, len(self.classes) - 1)
        confidence = random.uniform(0.7, 0.98)
        
        result = self._build_result(class_idx, confidence)
        result['demo_mode'] = True
        
        return result
    
    def get_supported_languages(self) -> list:
        """Return list of supported languages"""
        return self.supported_languages
    
    def set_language(self, language: str):
        """Set default language for predictions"""
        if language in self.supported_languages:
            self.default_language = language
        else:
            print(f"⚠ Language '{language}' not supported. Using '{self.default_language}'")


def preprocess_image_for_demo(image_path: str) -> Image.Image:
    """Load and return PIL Image from path"""
    return Image.open(image_path)


# Demo usage
if __name__ == "__main__":
    detector = DiseaseDetector()
    
    print("\n[*] Pocket Agronomist - Disease Detector")
    print("=" * 40)
    print(f"Supported languages: {detector.get_supported_languages()}")
    
    # Demo prediction
    print("\n[*] Running demo prediction...")
    result = detector._demo_prediction()
    
    print(f"\n[*] Detection Result:")
    print(f"   Disease: {result['disease_name']}")
    print(f"   Confidence: {result['confidence']}%")
    print(f"   Severity: {result['severity']}")
    print(f"   Crop: {result['crop']}")
    print(f"\n[*] Remedy:")
    print(f"   {result['remedy']}")
