import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  FlatList,
  TouchableOpacity,
  Image,
} from 'react-native';
import { COLORS } from '../App';

// Mock history data (in production, load from SQLite)
const MOCK_HISTORY = [
  {
    id: '1',
    disease: 'Early Blight',
    crop: 'Tomato',
    severity: 'Medium',
    confidence: 87.5,
    timestamp: '2024-12-14T10:30:00',
    location: { lat: 12.9716, lng: 77.5946 },
  },
  {
    id: '2',
    disease: 'Healthy',
    crop: 'Tomato',
    severity: 'None',
    confidence: 95.2,
    timestamp: '2024-12-13T14:20:00',
    location: { lat: 12.9720, lng: 77.5950 },
  },
  {
    id: '3',
    disease: 'Late Blight',
    crop: 'Potato',
    severity: 'Critical',
    confidence: 91.8,
    timestamp: '2024-12-12T09:15:00',
    location: { lat: 12.9710, lng: 77.5940 },
  },
];

export default function HistoryScreen({ navigation }) {
  const [history, setHistory] = useState([]);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    // In production, load from SQLite database
    loadHistory();
  }, []);

  const loadHistory = async () => {
    // Simulate loading from database
    setHistory(MOCK_HISTORY);
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'Low': return COLORS.severityLow;
      case 'Medium': return COLORS.severityMedium;
      case 'Critical': return COLORS.severityCritical;
      default: return COLORS.success;
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', {
      day: 'numeric',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const filteredHistory = filter === 'all' 
    ? history 
    : history.filter(item => item.severity === filter);

  const renderItem = ({ item }) => (
    <TouchableOpacity style={styles.historyCard}>
      <View style={styles.cardHeader}>
        <View style={styles.cropBadge}>
          <Text style={styles.cropEmoji}>
            {item.crop === 'Tomato' ? '🍅' : item.crop === 'Potato' ? '🥔' : '🌿'}
          </Text>
          <Text style={styles.cropText}>{item.crop}</Text>
        </View>
        <View style={[styles.severityBadge, { backgroundColor: getSeverityColor(item.severity) }]}>
          <Text style={styles.severityText}>{item.severity}</Text>
        </View>
      </View>

      <Text style={styles.diseaseName}>{item.disease}</Text>
      <Text style={styles.confidence}>{item.confidence}% confidence</Text>

      <View style={styles.cardFooter}>
        <Text style={styles.timestamp}>📅 {formatDate(item.timestamp)}</Text>
        {item.location && (
          <Text style={styles.location}>📍 Tagged</Text>
        )}
      </View>
    </TouchableOpacity>
  );

  return (
    <View style={styles.container}>
      {/* Filter Tabs */}
      <View style={styles.filterTabs}>
        {['all', 'Critical', 'Medium', 'Low', 'None'].map((filterOption) => (
          <TouchableOpacity
            key={filterOption}
            style={[
              styles.filterTab,
              filter === filterOption && styles.filterTabActive,
            ]}
            onPress={() => setFilter(filterOption)}
          >
            <Text style={[
              styles.filterText,
              filter === filterOption && styles.filterTextActive,
            ]}>
              {filterOption === 'all' ? 'All' : filterOption}
            </Text>
          </TouchableOpacity>
        ))}
      </View>

      {/* Stats Summary */}
      <View style={styles.statsRow}>
        <View style={styles.statItem}>
          <Text style={styles.statNumber}>{history.length}</Text>
          <Text style={styles.statLabel}>Total Scans</Text>
        </View>
        <View style={styles.statItem}>
          <Text style={[styles.statNumber, { color: COLORS.severityCritical }]}>
            {history.filter(h => h.severity === 'Critical').length}
          </Text>
          <Text style={styles.statLabel}>Critical</Text>
        </View>
        <View style={styles.statItem}>
          <Text style={[styles.statNumber, { color: COLORS.success }]}>
            {history.filter(h => h.severity === 'None').length}
          </Text>
          <Text style={styles.statLabel}>Healthy</Text>
        </View>
      </View>

      {/* History List */}
      {filteredHistory.length > 0 ? (
        <FlatList
          data={filteredHistory}
          renderItem={renderItem}
          keyExtractor={(item) => item.id}
          contentContainerStyle={styles.listContent}
          showsVerticalScrollIndicator={false}
        />
      ) : (
        <View style={styles.emptyState}>
          <Text style={styles.emptyIcon}>📋</Text>
          <Text style={styles.emptyText}>No scan history yet</Text>
          <Text style={styles.emptySubtext}>
            Start scanning leaves to build your history
          </Text>
          <TouchableOpacity
            style={styles.scanButton}
            onPress={() => navigation.navigate('Camera')}
          >
            <Text style={styles.scanButtonText}>📷 Scan Now</Text>
          </TouchableOpacity>
        </View>
      )}

      {/* Sync Status */}
      <View style={styles.syncStatus}>
        <Text style={styles.syncText}>
          ☁️ {history.filter(h => h.synced).length}/{history.length} synced
        </Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  filterTabs: {
    flexDirection: 'row',
    paddingHorizontal: 10,
    paddingVertical: 10,
    backgroundColor: COLORS.surface,
  },
  filterTab: {
    paddingHorizontal: 12,
    paddingVertical: 8,
    borderRadius: 20,
    marginHorizontal: 3,
    backgroundColor: COLORS.background,
  },
  filterTabActive: {
    backgroundColor: COLORS.primary,
  },
  filterText: {
    fontSize: 12,
    color: COLORS.textSecondary,
  },
  filterTextActive: {
    color: '#fff',
    fontWeight: 'bold',
  },
  statsRow: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    backgroundColor: COLORS.surface,
    paddingVertical: 15,
    marginBottom: 10,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.background,
  },
  statItem: {
    alignItems: 'center',
  },
  statNumber: {
    fontSize: 24,
    fontWeight: 'bold',
    color: COLORS.primary,
  },
  statLabel: {
    fontSize: 12,
    color: COLORS.textSecondary,
    marginTop: 3,
  },
  listContent: {
    padding: 15,
  },
  historyCard: {
    backgroundColor: COLORS.surface,
    borderRadius: 15,
    padding: 15,
    marginBottom: 12,
    elevation: 2,
  },
  cardHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 10,
  },
  cropBadge: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  cropEmoji: {
    fontSize: 20,
    marginRight: 5,
  },
  cropText: {
    color: COLORS.textSecondary,
    fontSize: 14,
  },
  severityBadge: {
    paddingHorizontal: 12,
    paddingVertical: 4,
    borderRadius: 12,
  },
  severityText: {
    color: '#fff',
    fontSize: 12,
    fontWeight: 'bold',
  },
  diseaseName: {
    fontSize: 18,
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 5,
  },
  confidence: {
    color: COLORS.primary,
    fontSize: 14,
  },
  cardFooter: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginTop: 10,
    paddingTop: 10,
    borderTopWidth: 1,
    borderTopColor: COLORS.background,
  },
  timestamp: {
    color: COLORS.textSecondary,
    fontSize: 12,
  },
  location: {
    color: COLORS.primary,
    fontSize: 12,
  },
  emptyState: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 30,
  },
  emptyIcon: {
    fontSize: 60,
    marginBottom: 15,
  },
  emptyText: {
    fontSize: 20,
    fontWeight: 'bold',
    color: COLORS.text,
  },
  emptySubtext: {
    color: COLORS.textSecondary,
    marginTop: 10,
    textAlign: 'center',
  },
  scanButton: {
    backgroundColor: COLORS.primary,
    paddingHorizontal: 30,
    paddingVertical: 12,
    borderRadius: 25,
    marginTop: 20,
  },
  scanButtonText: {
    color: '#fff',
    fontWeight: 'bold',
    fontSize: 16,
  },
  syncStatus: {
    padding: 10,
    backgroundColor: COLORS.surface,
    alignItems: 'center',
    borderTopWidth: 1,
    borderTopColor: COLORS.background,
  },
  syncText: {
    color: COLORS.textSecondary,
    fontSize: 12,
  },
});
