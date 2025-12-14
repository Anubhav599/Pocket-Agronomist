import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  Image,
  ScrollView,
  TouchableOpacity,
  Share,
} from 'react-native';
import * as Speech from 'expo-speech';
import { COLORS } from '../App';

export default function ResultScreen({ route, navigation }) {
  const { image, result, location } = route.params;
  const [language, setLanguage] = useState('en');

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'Low':
        return COLORS.severityLow;
      case 'Medium':
        return COLORS.severityMedium;
      case 'Critical':
        return COLORS.severityCritical;
      default:
        return COLORS.success;
    }
  };

  const getSeverityIcon = (severity) => {
    switch (severity) {
      case 'Low':
        return '🟢';
      case 'Medium':
        return '🟡';
      case 'Critical':
        return '🔴';
      default:
        return '✅';
    }
  };

  const speakResult = () => {
    const text = language === 'hi' 
      ? `रोग: ${result.name_hi}. गंभीरता: ${result.severity}. उपचार: ${result.remedy_hi}`
      : `Disease: ${result.name}. Severity: ${result.severity}. Treatment: ${result.remedy}`;
    
    Speech.speak(text, {
      language: language === 'hi' ? 'hi-IN' : 'en-US',
      rate: 0.9,
    });
  };

  const shareResult = async () => {
    try {
      await Share.share({
        message: `🌱 Pocket Agronomist Detection\n\n` +
          `Disease: ${result.name}\n` +
          `Severity: ${result.severity}\n` +
          `Confidence: ${result.confidence}%\n` +
          `Crop: ${result.crop}\n\n` +
          `Treatment: ${result.remedy}\n\n` +
          `Detected by Pocket Agronomist - GenX Innovators`,
      });
    } catch (error) {
      console.error('Error sharing:', error);
    }
  };

  const saveToHistory = () => {
    // In production, save to SQLite database
    console.log('Saving to history:', {
      ...result,
      location,
      timestamp: new Date().toISOString(),
    });
  };

  useEffect(() => {
    saveToHistory();
  }, []);

  const displayName = language === 'hi' ? result.name_hi : result.name;
  const displayDesc = language === 'hi' ? result.description_hi : result.description;
  const displayRemedy = language === 'hi' ? result.remedy_hi : result.remedy;

  return (
    <ScrollView style={styles.container}>
      {/* Image Preview */}
      <View style={styles.imageContainer}>
        <Image source={{ uri: image }} style={styles.image} />
        <View style={styles.confidenceBadge}>
          <Text style={styles.confidenceText}>{result.confidence}% Match</Text>
        </View>
      </View>

      {/* Language Toggle */}
      <View style={styles.languageToggle}>
        <TouchableOpacity
          style={[styles.langButton, language === 'en' && styles.langButtonActive]}
          onPress={() => setLanguage('en')}
        >
          <Text style={[styles.langText, language === 'en' && styles.langTextActive]}>
            🇬🇧 English
          </Text>
        </TouchableOpacity>
        <TouchableOpacity
          style={[styles.langButton, language === 'hi' && styles.langButtonActive]}
          onPress={() => setLanguage('hi')}
        >
          <Text style={[styles.langText, language === 'hi' && styles.langTextActive]}>
            🇮🇳 हिंदी
          </Text>
        </TouchableOpacity>
      </View>

      {/* Disease Card */}
      <View style={styles.resultCard}>
        <View style={styles.diseaseHeader}>
          <Text style={styles.cropLabel}>{result.crop}</Text>
          <View style={[styles.severityBadge, { backgroundColor: getSeverityColor(result.severity) }]}>
            <Text style={styles.severityText}>
              {getSeverityIcon(result.severity)} {result.severity}
            </Text>
          </View>
        </View>

        <Text style={styles.diseaseName}>{displayName}</Text>
        <Text style={styles.diseaseDescription}>{displayDesc}</Text>
      </View>

      {/* Remedy Card */}
      <View style={styles.remedyCard}>
        <View style={styles.remedyHeader}>
          <Text style={styles.remedyTitle}>💊 {language === 'hi' ? 'उपचार' : 'Treatment'}</Text>
          <TouchableOpacity style={styles.speakButton} onPress={speakResult}>
            <Text style={styles.speakButtonText}>🔊</Text>
          </TouchableOpacity>
        </View>
        <Text style={styles.remedyText}>{displayRemedy}</Text>
      </View>

      {/* Location Info */}
      {location && (
        <View style={styles.locationCard}>
          <Text style={styles.locationTitle}>📍 {language === 'hi' ? 'स्थान' : 'Location Tagged'}</Text>
          <Text style={styles.locationText}>
            {location.latitude.toFixed(4)}, {location.longitude.toFixed(4)}
          </Text>
          <Text style={styles.locationNote}>
            {language === 'hi' 
              ? 'यह डेटा रोग प्रकोप मानचित्र के लिए सहेजा जाएगा'
              : 'This data will help map disease outbreaks'
            }
          </Text>
        </View>
      )}

      {/* Action Buttons */}
      <View style={styles.actions}>
        <TouchableOpacity style={styles.shareButton} onPress={shareResult}>
          <Text style={styles.shareButtonText}>📤 {language === 'hi' ? 'साझा करें' : 'Share'}</Text>
        </TouchableOpacity>

        <TouchableOpacity 
          style={styles.scanAgainButton} 
          onPress={() => navigation.navigate('Camera')}
        >
          <Text style={styles.scanAgainText}>📷 {language === 'hi' ? 'फिर से स्कैन करें' : 'Scan Again'}</Text>
        </TouchableOpacity>
      </View>

      {/* Home Button */}
      <TouchableOpacity 
        style={styles.homeButton} 
        onPress={() => navigation.navigate('Home')}
      >
        <Text style={styles.homeButtonText}>🏠 {language === 'hi' ? 'होम पर जाएं' : 'Go Home'}</Text>
      </TouchableOpacity>

      <View style={styles.footer} />
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  imageContainer: {
    position: 'relative',
  },
  image: {
    width: '100%',
    height: 250,
  },
  confidenceBadge: {
    position: 'absolute',
    bottom: 15,
    right: 15,
    backgroundColor: COLORS.primary,
    paddingHorizontal: 15,
    paddingVertical: 8,
    borderRadius: 20,
  },
  confidenceText: {
    color: '#fff',
    fontWeight: 'bold',
  },
  languageToggle: {
    flexDirection: 'row',
    justifyContent: 'center',
    paddingVertical: 15,
    gap: 10,
  },
  langButton: {
    paddingHorizontal: 20,
    paddingVertical: 10,
    borderRadius: 20,
    backgroundColor: COLORS.surface,
  },
  langButtonActive: {
    backgroundColor: COLORS.primary,
  },
  langText: {
    color: COLORS.text,
    fontWeight: '500',
  },
  langTextActive: {
    color: '#fff',
  },
  resultCard: {
    backgroundColor: COLORS.surface,
    marginHorizontal: 15,
    borderRadius: 15,
    padding: 20,
    marginBottom: 15,
    elevation: 3,
  },
  diseaseHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 10,
  },
  cropLabel: {
    color: COLORS.textSecondary,
    fontSize: 14,
  },
  severityBadge: {
    paddingHorizontal: 15,
    paddingVertical: 5,
    borderRadius: 15,
  },
  severityText: {
    color: '#fff',
    fontWeight: 'bold',
    fontSize: 14,
  },
  diseaseName: {
    fontSize: 24,
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 10,
  },
  diseaseDescription: {
    color: COLORS.textSecondary,
    lineHeight: 22,
  },
  remedyCard: {
    backgroundColor: '#E8F5E9',
    marginHorizontal: 15,
    borderRadius: 15,
    padding: 20,
    marginBottom: 15,
    borderLeftWidth: 4,
    borderLeftColor: COLORS.primary,
  },
  remedyHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 10,
  },
  remedyTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: COLORS.primaryDark,
  },
  speakButton: {
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: COLORS.primary,
    justifyContent: 'center',
    alignItems: 'center',
  },
  speakButtonText: {
    fontSize: 18,
  },
  remedyText: {
    color: COLORS.text,
    lineHeight: 24,
    fontSize: 16,
  },
  locationCard: {
    backgroundColor: COLORS.surface,
    marginHorizontal: 15,
    borderRadius: 15,
    padding: 15,
    marginBottom: 15,
  },
  locationTitle: {
    fontSize: 14,
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 5,
  },
  locationText: {
    color: COLORS.primary,
    fontFamily: 'monospace',
  },
  locationNote: {
    color: COLORS.textSecondary,
    fontSize: 12,
    marginTop: 5,
  },
  actions: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    paddingHorizontal: 15,
    marginBottom: 15,
  },
  shareButton: {
    backgroundColor: COLORS.surface,
    paddingHorizontal: 25,
    paddingVertical: 12,
    borderRadius: 25,
    borderWidth: 2,
    borderColor: COLORS.primary,
  },
  shareButtonText: {
    color: COLORS.primary,
    fontWeight: 'bold',
  },
  scanAgainButton: {
    backgroundColor: COLORS.primary,
    paddingHorizontal: 25,
    paddingVertical: 12,
    borderRadius: 25,
  },
  scanAgainText: {
    color: '#fff',
    fontWeight: 'bold',
  },
  homeButton: {
    marginHorizontal: 15,
    backgroundColor: COLORS.textSecondary,
    paddingVertical: 15,
    borderRadius: 15,
    alignItems: 'center',
  },
  homeButtonText: {
    color: '#fff',
    fontWeight: 'bold',
    fontSize: 16,
  },
  footer: {
    height: 30,
  },
});
