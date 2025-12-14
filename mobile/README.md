# 📱 Pocket Agronomist Mobile App

React Native / Expo mobile application for offline crop disease detection.

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- npm or yarn
- Expo CLI: `npm install -g expo-cli`
- Expo Go app on your phone (for testing)

### Installation

```bash
cd mobile

# Install dependencies
npm install

# Start development server
npm start
# OR
expo start
```

### Running on Device

1. Install **Expo Go** from Play Store / App Store
2. Scan QR code from terminal with Expo Go app
3. App will load on your phone

## 📁 Project Structure

```
mobile/
├── App.js                 # Main entry with navigation
├── app.json               # Expo configuration
├── package.json           # Dependencies
├── babel.config.js        # Babel config
├── screens/
│   ├── HomeScreen.js      # Home with scan button
│   ├── CameraScreen.js    # Camera capture + gallery
│   ├── ResultScreen.js    # Disease result display
│   ├── HistoryScreen.js   # Scan history list
│   └── SettingsScreen.js  # App settings
└── assets/                # Icons and images
```

## ✨ Features

| Feature | Implementation |
|---------|----------------|
| 📷 Camera Capture | expo-camera |
| 📁 Gallery Picker | expo-image-picker |
| 📍 Geo-Tagging | expo-location |
| 🔊 Text-to-Speech | expo-speech |
| 💾 Offline Storage | expo-sqlite |
| 🌐 Multilingual | English + Hindi |

## 🎨 Screens

### Home Screen
- Hero section with app branding
- Large "Scan Leaf" button
- Feature cards (Offline, Fast, Accurate, Remedies)
- Quick navigation to History/Settings

### Camera Screen
- Live camera preview with guide frame
- Photo capture button
- Gallery picker option
- Auto location tagging

### Result Screen
- Disease name with severity badge
- Confidence percentage
- Treatment recommendations
- Language toggle (EN/HI)
- Text-to-speech button
- Share functionality

### History Screen
- Filter by severity
- Stats summary (total/critical/healthy)
- Detection cards with timestamp
- Sync status indicator

### Settings Screen
- Language selection
- Privacy controls
- Data sync options
- About section

## 🔧 Configuration

Edit `app.json` to customize:
- App name and slug
- Bundle identifiers
- Permissions
- Splash screen colors

## 📦 Building for Production

```bash
# Build Android APK
expo build:android -t apk

# Build iOS (requires Mac)
expo build:ios

# Or use EAS Build (recommended)
eas build --platform android
```

## 🔗 Integrating TFLite Model

The current implementation uses simulated inference. To integrate the real model:

1. Add `react-native-tflite` package
2. Copy trained `.tflite` model to assets
3. Update `CameraScreen.js` to use TFLite interpreter
4. Replace `simulateInference()` with actual model call

## 👥 Team

**GenX Innovators**  
Lead: Anubhav Jain
