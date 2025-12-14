import React from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  Image,
  ScrollView,
  SafeAreaView,
} from 'react-native';
import { COLORS } from '../App';

export default function HomeScreen({ navigation }) {
  return (
    <SafeAreaView style={styles.container}>
      <ScrollView contentContainerStyle={styles.scrollContent}>
        {/* Hero Section */}
        <View style={styles.hero}>
          <Text style={styles.heroIcon}>🌱</Text>
          <Text style={styles.heroTitle}>Pocket Agronomist</Text>
          <Text style={styles.heroSubtitle}>
            AI-Powered Crop Disease Detection
          </Text>
          <View style={styles.offlineBadge}>
            <Text style={styles.offlineBadgeText}>✓ Works Offline</Text>
          </View>
        </View>

        {/* Main Action Button */}
        <TouchableOpacity
          style={styles.scanButton}
          onPress={() => navigation.navigate('Camera')}
        >
          <Text style={styles.scanButtonIcon}>📷</Text>
          <Text style={styles.scanButtonText}>Scan Leaf</Text>
          <Text style={styles.scanButtonSubtext}>
            Take a photo to detect diseases
          </Text>
        </TouchableOpacity>

        {/* Feature Cards */}
        <View style={styles.featuresGrid}>
          <View style={styles.featureCard}>
            <Text style={styles.featureIcon}>⚡</Text>
            <Text style={styles.featureTitle}>Fast</Text>
            <Text style={styles.featureDesc}>Results in 2 sec</Text>
          </View>

          <View style={styles.featureCard}>
            <Text style={styles.featureIcon}>📵</Text>
            <Text style={styles.featureTitle}>Offline</Text>
            <Text style={styles.featureDesc}>No internet needed</Text>
          </View>

          <View style={styles.featureCard}>
            <Text style={styles.featureIcon}>🎯</Text>
            <Text style={styles.featureTitle}>Accurate</Text>
            <Text style={styles.featureDesc}>98%+ detection rate</Text>
          </View>

          <View style={styles.featureCard}>
            <Text style={styles.featureIcon}>💊</Text>
            <Text style={styles.featureTitle}>Remedies</Text>
            <Text style={styles.featureDesc}>Treatment advice</Text>
          </View>
        </View>

        {/* Quick Actions */}
        <View style={styles.quickActions}>
          <TouchableOpacity
            style={styles.actionButton}
            onPress={() => navigation.navigate('History')}
          >
            <Text style={styles.actionIcon}>📋</Text>
            <Text style={styles.actionText}>History</Text>
          </TouchableOpacity>

          <TouchableOpacity
            style={styles.actionButton}
            onPress={() => navigation.navigate('Settings')}
          >
            <Text style={styles.actionIcon}>⚙️</Text>
            <Text style={styles.actionText}>Settings</Text>
          </TouchableOpacity>
        </View>

        {/* Supported Crops */}
        <View style={styles.cropsSection}>
          <Text style={styles.sectionTitle}>Supported Crops</Text>
          <View style={styles.cropsList}>
            <View style={styles.cropItem}>
              <Text style={styles.cropIcon}>🍅</Text>
              <Text style={styles.cropName}>Tomato</Text>
            </View>
            <View style={styles.cropItem}>
              <Text style={styles.cropIcon}>🥔</Text>
              <Text style={styles.cropName}>Potato</Text>
            </View>
            <View style={styles.cropItem}>
              <Text style={styles.cropIcon}>🌶️</Text>
              <Text style={styles.cropName}>Pepper</Text>
            </View>
            <View style={styles.cropItem}>
              <Text style={styles.cropIcon}>🌽</Text>
              <Text style={styles.cropName}>Corn</Text>
            </View>
          </View>
        </View>

        {/* Footer */}
        <View style={styles.footer}>
          <Text style={styles.footerText}>
            GenX Innovators | Lead: Anubhav Jain
          </Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  scrollContent: {
    padding: 20,
  },
  hero: {
    alignItems: 'center',
    marginBottom: 30,
  },
  heroIcon: {
    fontSize: 60,
    marginBottom: 10,
  },
  heroTitle: {
    fontSize: 28,
    fontWeight: 'bold',
    color: COLORS.primary,
  },
  heroSubtitle: {
    fontSize: 16,
    color: COLORS.textSecondary,
    marginTop: 5,
  },
  offlineBadge: {
    backgroundColor: COLORS.primaryLight,
    paddingHorizontal: 15,
    paddingVertical: 5,
    borderRadius: 20,
    marginTop: 10,
  },
  offlineBadgeText: {
    color: COLORS.primaryDark,
    fontWeight: '600',
  },
  scanButton: {
    backgroundColor: COLORS.primary,
    borderRadius: 20,
    padding: 25,
    alignItems: 'center',
    marginBottom: 25,
    elevation: 5,
    shadowColor: COLORS.primary,
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.3,
    shadowRadius: 8,
  },
  scanButtonIcon: {
    fontSize: 40,
    marginBottom: 10,
  },
  scanButtonText: {
    color: '#fff',
    fontSize: 24,
    fontWeight: 'bold',
  },
  scanButtonSubtext: {
    color: 'rgba(255,255,255,0.8)',
    fontSize: 14,
    marginTop: 5,
  },
  featuresGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'space-between',
    marginBottom: 25,
  },
  featureCard: {
    backgroundColor: COLORS.surface,
    borderRadius: 15,
    padding: 15,
    width: '48%',
    alignItems: 'center',
    marginBottom: 15,
    elevation: 2,
  },
  featureIcon: {
    fontSize: 28,
    marginBottom: 8,
  },
  featureTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: COLORS.text,
  },
  featureDesc: {
    fontSize: 12,
    color: COLORS.textSecondary,
    textAlign: 'center',
  },
  quickActions: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    marginBottom: 25,
  },
  actionButton: {
    backgroundColor: COLORS.surface,
    borderRadius: 15,
    padding: 20,
    alignItems: 'center',
    width: '45%',
    elevation: 2,
  },
  actionIcon: {
    fontSize: 24,
    marginBottom: 8,
  },
  actionText: {
    fontSize: 16,
    color: COLORS.text,
    fontWeight: '500',
  },
  cropsSection: {
    backgroundColor: COLORS.surface,
    borderRadius: 15,
    padding: 20,
    marginBottom: 20,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 15,
  },
  cropsList: {
    flexDirection: 'row',
    justifyContent: 'space-around',
  },
  cropItem: {
    alignItems: 'center',
  },
  cropIcon: {
    fontSize: 30,
    marginBottom: 5,
  },
  cropName: {
    fontSize: 12,
    color: COLORS.textSecondary,
  },
  footer: {
    alignItems: 'center',
    paddingVertical: 20,
  },
  footerText: {
    color: COLORS.textSecondary,
    fontSize: 12,
  },
});
