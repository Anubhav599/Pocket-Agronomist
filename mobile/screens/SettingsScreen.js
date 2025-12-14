import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  Switch,
  Alert,
} from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { COLORS } from '../App';

const LANGUAGES = [
  { code: 'en', name: 'English', flag: '🇬🇧' },
  { code: 'hi', name: 'हिंदी', flag: '🇮🇳' },
];

export default function SettingsScreen({ navigation }) {
  const [language, setLanguage] = useState('en');
  const [autoSync, setAutoSync] = useState(true);
  const [locationTracking, setLocationTracking] = useState(true);
  const [audioFeedback, setAudioFeedback] = useState(true);
  const [darkMode, setDarkMode] = useState(false);

  useEffect(() => {
    loadSettings();
  }, []);

  const loadSettings = async () => {
    try {
      const savedLang = await AsyncStorage.getItem('language');
      const savedAutoSync = await AsyncStorage.getItem('autoSync');
      const savedLocation = await AsyncStorage.getItem('locationTracking');
      const savedAudio = await AsyncStorage.getItem('audioFeedback');
      
      if (savedLang) setLanguage(savedLang);
      if (savedAutoSync !== null) setAutoSync(savedAutoSync === 'true');
      if (savedLocation !== null) setLocationTracking(savedLocation === 'true');
      if (savedAudio !== null) setAudioFeedback(savedAudio === 'true');
    } catch (error) {
      console.log('Error loading settings:', error);
    }
  };

  const saveSettings = async (key, value) => {
    try {
      await AsyncStorage.setItem(key, String(value));
    } catch (error) {
      console.log('Error saving setting:', error);
    }
  };

  const handleLanguageChange = (langCode) => {
    setLanguage(langCode);
    saveSettings('language', langCode);
  };

  const handleClearHistory = () => {
    Alert.alert(
      'Clear History',
      'Are you sure you want to delete all scan history? This cannot be undone.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Clear',
          style: 'destructive',
          onPress: async () => {
            // In production, clear SQLite database
            Alert.alert('Success', 'History cleared successfully');
          },
        },
      ]
    );
  };

  const handleSyncNow = () => {
    Alert.alert(
      'Sync Data',
      'Syncing detection data to help map disease outbreaks...',
      [{ text: 'OK' }]
    );
  };

  return (
    <ScrollView style={styles.container}>
      {/* Language Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>🌐 Language / भाषा</Text>
        <View style={styles.languageOptions}>
          {LANGUAGES.map((lang) => (
            <TouchableOpacity
              key={lang.code}
              style={[
                styles.languageOption,
                language === lang.code && styles.languageOptionActive,
              ]}
              onPress={() => handleLanguageChange(lang.code)}
            >
              <Text style={styles.languageFlag}>{lang.flag}</Text>
              <Text style={[
                styles.languageName,
                language === lang.code && styles.languageNameActive,
              ]}>
                {lang.name}
              </Text>
              {language === lang.code && (
                <Text style={styles.checkmark}>✓</Text>
              )}
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Privacy & Data Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>🔒 Privacy & Data</Text>
        
        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>📍 Location Tracking</Text>
            <Text style={styles.settingDesc}>
              Tag disease locations for outbreak mapping
            </Text>
          </View>
          <Switch
            value={locationTracking}
            onValueChange={(value) => {
              setLocationTracking(value);
              saveSettings('locationTracking', value);
            }}
            trackColor={{ true: COLORS.primary }}
            thumbColor="#fff"
          />
        </View>

        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>☁️ Auto Sync</Text>
            <Text style={styles.settingDesc}>
              Sync data when internet is available
            </Text>
          </View>
          <Switch
            value={autoSync}
            onValueChange={(value) => {
              setAutoSync(value);
              saveSettings('autoSync', value);
            }}
            trackColor={{ true: COLORS.primary }}
            thumbColor="#fff"
          />
        </View>
      </View>

      {/* Accessibility Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>♿ Accessibility</Text>
        
        <View style={styles.settingRow}>
          <View style={styles.settingInfo}>
            <Text style={styles.settingLabel}>🔊 Audio Feedback</Text>
            <Text style={styles.settingDesc}>
              Read results aloud in selected language
            </Text>
          </View>
          <Switch
            value={audioFeedback}
            onValueChange={(value) => {
              setAudioFeedback(value);
              saveSettings('audioFeedback', value);
            }}
            trackColor={{ true: COLORS.primary }}
            thumbColor="#fff"
          />
        </View>
      </View>

      {/* Data Management Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>📊 Data Management</Text>
        
        <TouchableOpacity style={styles.actionButton} onPress={handleSyncNow}>
          <Text style={styles.actionIcon}>☁️</Text>
          <View style={styles.actionInfo}>
            <Text style={styles.actionLabel}>Sync Now</Text>
            <Text style={styles.actionDesc}>Upload pending detections</Text>
          </View>
          <Text style={styles.actionArrow}>→</Text>
        </TouchableOpacity>

        <TouchableOpacity 
          style={[styles.actionButton, styles.dangerButton]} 
          onPress={handleClearHistory}
        >
          <Text style={styles.actionIcon}>🗑️</Text>
          <View style={styles.actionInfo}>
            <Text style={[styles.actionLabel, styles.dangerText]}>Clear History</Text>
            <Text style={styles.actionDesc}>Delete all local data</Text>
          </View>
          <Text style={styles.actionArrow}>→</Text>
        </TouchableOpacity>
      </View>

      {/* About Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>ℹ️ About</Text>
        
        <View style={styles.aboutCard}>
          <Text style={styles.appName}>🌱 Pocket Agronomist</Text>
          <Text style={styles.version}>Version 1.0.0</Text>
          <Text style={styles.teamInfo}>
            Team: GenX Innovators{'\n'}
            Lead: Anubhav Jain
          </Text>
        </View>

        <View style={styles.modelInfo}>
          <Text style={styles.modelTitle}>AI Model Info</Text>
          <View style={styles.modelRow}>
            <Text style={styles.modelLabel}>Architecture:</Text>
            <Text style={styles.modelValue}>YOLOv8 Nano</Text>
          </View>
          <View style={styles.modelRow}>
            <Text style={styles.modelLabel}>Size:</Text>
            <Text style={styles.modelValue}>&lt; 20 MB</Text>
          </View>
          <View style={styles.modelRow}>
            <Text style={styles.modelLabel}>Crops:</Text>
            <Text style={styles.modelValue}>Tomato, Potato, Pepper</Text>
          </View>
          <View style={styles.modelRow}>
            <Text style={styles.modelLabel}>Diseases:</Text>
            <Text style={styles.modelValue}>5 classes</Text>
          </View>
        </View>
      </View>

      <View style={styles.footer}>
        <Text style={styles.footerText}>
          Made with ❤️ for farmers
        </Text>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  section: {
    backgroundColor: COLORS.surface,
    marginTop: 15,
    paddingHorizontal: 20,
    paddingVertical: 15,
  },
  sectionTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 15,
  },
  languageOptions: {
    gap: 10,
  },
  languageOption: {
    flexDirection: 'row',
    alignItems: 'center',
    padding: 15,
    borderRadius: 12,
    backgroundColor: COLORS.background,
  },
  languageOptionActive: {
    backgroundColor: '#E8F5E9',
    borderWidth: 2,
    borderColor: COLORS.primary,
  },
  languageFlag: {
    fontSize: 24,
    marginRight: 15,
  },
  languageName: {
    fontSize: 16,
    color: COLORS.text,
    flex: 1,
  },
  languageNameActive: {
    fontWeight: 'bold',
    color: COLORS.primary,
  },
  checkmark: {
    fontSize: 18,
    color: COLORS.primary,
    fontWeight: 'bold',
  },
  settingRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 12,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.background,
  },
  settingInfo: {
    flex: 1,
    marginRight: 15,
  },
  settingLabel: {
    fontSize: 16,
    color: COLORS.text,
    marginBottom: 3,
  },
  settingDesc: {
    fontSize: 12,
    color: COLORS.textSecondary,
  },
  actionButton: {
    flexDirection: 'row',
    alignItems: 'center',
    padding: 15,
    borderRadius: 12,
    backgroundColor: COLORS.background,
    marginBottom: 10,
  },
  dangerButton: {
    backgroundColor: '#FFEBEE',
  },
  actionIcon: {
    fontSize: 24,
    marginRight: 15,
  },
  actionInfo: {
    flex: 1,
  },
  actionLabel: {
    fontSize: 16,
    color: COLORS.text,
    fontWeight: '500',
  },
  dangerText: {
    color: COLORS.error,
  },
  actionDesc: {
    fontSize: 12,
    color: COLORS.textSecondary,
  },
  actionArrow: {
    fontSize: 18,
    color: COLORS.textSecondary,
  },
  aboutCard: {
    backgroundColor: COLORS.background,
    padding: 20,
    borderRadius: 12,
    alignItems: 'center',
    marginBottom: 15,
  },
  appName: {
    fontSize: 20,
    fontWeight: 'bold',
    color: COLORS.primary,
    marginBottom: 5,
  },
  version: {
    color: COLORS.textSecondary,
    marginBottom: 10,
  },
  teamInfo: {
    textAlign: 'center',
    color: COLORS.text,
    lineHeight: 22,
  },
  modelInfo: {
    backgroundColor: COLORS.background,
    padding: 15,
    borderRadius: 12,
  },
  modelTitle: {
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 10,
  },
  modelRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    paddingVertical: 5,
  },
  modelLabel: {
    color: COLORS.textSecondary,
  },
  modelValue: {
    color: COLORS.text,
    fontWeight: '500',
  },
  footer: {
    padding: 30,
    alignItems: 'center',
  },
  footerText: {
    color: COLORS.textSecondary,
  },
});
