"""
Pocket Agronomist - Streamlit Web Demo
Offline-first crop disease detection with severity grading
"""

import streamlit as st
import numpy as np
from PIL import Image
from pathlib import Path
import json
import sys
import time

# Add parent directory for imports
sys.path.insert(0, str(Path(__file__).parent))

from inference import DiseaseDetector

# Page configuration
st.set_page_config(
    page_title="🌱 Pocket Agronomist",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for premium look
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-green: #2E7D32;
        --light-green: #81C784;
        --dark-bg: #1a1a2e;
        --card-bg: #16213e;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #2E7D32 0%, #1B5E20 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(46, 125, 50, 0.3);
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1.1rem;
    }
    
    /* Result card */
    .result-card {
        background: linear-gradient(145deg, #ffffff 0%, #f5f5f5 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        border-left: 5px solid #2E7D32;
    }
    
    /* Severity badges */
    .severity-low {
        background: linear-gradient(135deg, #81C784 0%, #66BB6A 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 600;
        display: inline-block;
    }
    
    .severity-medium {
        background: linear-gradient(135deg, #FFB74D 0%, #FFA726 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 600;
        display: inline-block;
    }
    
    .severity-critical {
        background: linear-gradient(135deg, #E57373 0%, #EF5350 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 600;
        display: inline-block;
    }
    
    .severity-none {
        background: linear-gradient(135deg, #4CAF50 0%, #43A047 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: 600;
        display: inline-block;
    }
    
    /* Confidence meter */
    .confidence-meter {
        background: #e0e0e0;
        border-radius: 10px;
        height: 20px;
        margin: 0.5rem 0;
        overflow: hidden;
    }
    
    .confidence-fill {
        background: linear-gradient(90deg, #2E7D32 0%, #4CAF50 100%);
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    /* Remedy box */
    .remedy-box {
        background: #E8F5E9;
        border-radius: 10px;
        padding: 1rem;
        margin-top: 1rem;
        border: 1px solid #C8E6C9;
    }
    
    .remedy-box h4 {
        color: #2E7D32;
        margin: 0 0 0.5rem 0;
    }
    
    /* Feature cards */
    .feature-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        transition: transform 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    /* Upload area */
    .upload-area {
        border: 2px dashed #2E7D32;
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        background: #f8fff8;
        transition: all 0.3s ease;
    }
    
    .upload-area:hover {
        background: #e8f5e9;
        border-color: #1B5E20;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Animated pulse for live detection */
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(46, 125, 50, 0.4); }
        70% { box-shadow: 0 0 0 10px rgba(46, 125, 50, 0); }
        100% { box-shadow: 0 0 0 0 rgba(46, 125, 50, 0); }
    }
    
    .live-indicator {
        animation: pulse 2s infinite;
        display: inline-block;
        width: 12px;
        height: 12px;
        background: #4CAF50;
        border-radius: 50%;
        margin-right: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize detector
@st.cache_resource
def load_detector():
    return DiseaseDetector()

detector = load_detector()

# Language selection
LANGUAGES = {
    'en': '🇬🇧 English',
    'hi': '🇮🇳 हिंदी'
}

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    
    # Language selector
    selected_lang = st.selectbox(
        "🌐 Language / भाषा",
        options=list(LANGUAGES.keys()),
        format_func=lambda x: LANGUAGES[x],
        index=0
    )
    detector.set_language(selected_lang)
    
    st.markdown("---")
    
    # Offline status indicator
    st.markdown("""
    <div style='background: #E8F5E9; padding: 1rem; border-radius: 10px; text-align: center;'>
        <span class='live-indicator'></span>
        <strong style='color: #2E7D32;'>Offline Ready</strong>
        <p style='font-size: 0.8rem; color: #666; margin: 0.5rem 0 0 0;'>
            All processing happens on your device
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Info section
    st.markdown("### 📊 Model Info")
    st.markdown("""
    - **Model**: YOLOv8 Nano
    - **Size**: < 20 MB
    - **Classes**: 5 diseases
    - **Crop**: Tomato
    """)
    
    st.markdown("---")
    
    # About
    st.markdown("### 📱 About")
    st.markdown("""
    **Pocket Agronomist** helps farmers 
    identify crop diseases instantly 
    using AI - even without internet!
    """)

# Main content
st.markdown("""
<div class='main-header'>
    <h1>🌱 Pocket Agronomist</h1>
    <p>AI-Powered Crop Disease Detection | Edge AI | Offline-First</p>
</div>
""", unsafe_allow_html=True)

# Feature highlights
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>📵</div>
        <strong>Offline Ready</strong>
        <p style='font-size: 0.85rem; color: #666;'>Works without internet</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>⚡</div>
        <strong>Fast Detection</strong>
        <p style='font-size: 0.85rem; color: #666;'>Results in < 2 seconds</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>🎯</div>
        <strong>Severity Grading</strong>
        <p style='font-size: 0.85rem; color: #666;'>Low / Medium / Critical</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>🌍</div>
        <strong>Multilingual</strong>
        <p style='font-size: 0.85rem; color: #666;'>English & Hindi</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Main detection area
col_left, col_right = st.columns([1, 1])

with col_left:
    st.markdown("### 📸 Upload Leaf Image")
    
    uploaded_file = st.file_uploader(
        "Drop an image of the affected leaf",
        type=['jpg', 'jpeg', 'png'],
        help="Take a clear photo of the leaf showing symptoms"
    )
    
    # Camera input option
    use_camera = st.checkbox("📷 Use Camera Instead")
    
    if use_camera:
        camera_image = st.camera_input("Capture leaf image")
        if camera_image:
            uploaded_file = camera_image
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)

with col_right:
    st.markdown("### 🔍 Detection Results")
    
    if uploaded_file:
        # Show loading animation
        with st.spinner("🔄 Analyzing leaf..."):
            start_time = time.time()
            
            # Run prediction
            image = Image.open(uploaded_file)
            result = detector.predict(image)
            
            inference_time = time.time() - start_time
        
        # Display results
        if result.get('demo_mode'):
            st.warning("⚠️ Running in demo mode. Train the model for actual predictions.")
        
        # Disease name
        st.markdown(f"""
        <div class='result-card'>
            <h3 style='margin: 0; color: #1B5E20;'>🦠 {result['disease_name']}</h3>
            <p style='color: #666; margin: 0.5rem 0;'>{result['description']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Confidence and severity
        col_conf, col_sev = st.columns(2)
        
        with col_conf:
            st.markdown("#### 📊 Confidence")
            st.markdown(f"""
            <div class='confidence-meter'>
                <div class='confidence-fill' style='width: {result['confidence']}%;'></div>
            </div>
            <p style='text-align: center; font-weight: 600; color: #2E7D32;'>{result['confidence']}%</p>
            """, unsafe_allow_html=True)
        
        with col_sev:
            st.markdown("#### ⚠️ Severity")
            severity = result['severity']
            severity_class = f"severity-{severity.lower()}"
            st.markdown(f"""
            <div style='text-align: center; padding-top: 0.5rem;'>
                <span class='{severity_class}'>{severity}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Remedy
        st.markdown(f"""
        <div class='remedy-box'>
            <h4>💊 Recommended Treatment</h4>
            <p>{result['remedy']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Inference time
        st.markdown(f"""
        <p style='text-align: center; color: #888; font-size: 0.85rem; margin-top: 1rem;'>
            ⚡ Detection completed in {inference_time:.2f}s
        </p>
        """, unsafe_allow_html=True)
        
        # Download report button
        report_data = {
            "disease": result['disease_name'],
            "confidence": result['confidence'],
            "severity": result['severity'],
            "remedy": result['remedy'],
            "crop": result['crop'],
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        st.download_button(
            label="📥 Download Report",
            data=json.dumps(report_data, indent=2, ensure_ascii=False),
            file_name=f"diagnosis_{time.strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )
    
    else:
        st.info("👆 Upload or capture a leaf image to start detection")
        
        # Sample images hint
        st.markdown("""
        <div style='background: #FFF3E0; padding: 1rem; border-radius: 10px; margin-top: 1rem;'>
            <strong>💡 Tips for best results:</strong>
            <ul style='margin: 0.5rem 0 0 0; padding-left: 1.2rem;'>
                <li>Take photo in good lighting</li>
                <li>Focus on the affected area</li>
                <li>Keep leaf flat and visible</li>
                <li>Avoid shadows on the leaf</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# Footer with geo-tracking info
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888; font-size: 0.9rem;'>
    <p>📍 <strong>Geo-Hotspots:</strong> When online, your detections help build disease outbreak maps for your region.</p>
    <p>🔒 Your data stays on your device until you choose to sync.</p>
</div>
""", unsafe_allow_html=True)
