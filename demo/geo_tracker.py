"""
Pocket Agronomist - Geo-Location Tracker
Handles location tagging and heat map data for disease outbreaks
"""

import json
import sqlite3
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import uuid


class GeoTracker:
    """
    Tracks disease detections with geo-location for heat map visualization.
    Stores data locally in SQLite and syncs when connectivity is restored.
    """
    
    def __init__(self, db_path: str = None):
        if db_path:
            self.db_path = Path(db_path)
        else:
            self.db_path = Path(__file__).parent.parent / "data" / "detections.db"
        
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_database()
    
    def _init_database(self):
        """Initialize SQLite database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Detections table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS detections (
                id TEXT PRIMARY KEY,
                disease_class TEXT NOT NULL,
                severity TEXT NOT NULL,
                confidence REAL NOT NULL,
                latitude REAL,
                longitude REAL,
                timestamp TEXT NOT NULL,
                synced INTEGER DEFAULT 0,
                crop TEXT,
                notes TEXT
            )
        """)
        
        # Sync queue table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sync_queue (
                id TEXT PRIMARY KEY,
                detection_id TEXT NOT NULL,
                created_at TEXT NOT NULL,
                attempts INTEGER DEFAULT 0,
                last_attempt TEXT,
                FOREIGN KEY (detection_id) REFERENCES detections(id)
            )
        """)
        
        conn.commit()
        conn.close()
    
    def add_detection(
        self,
        disease_class: str,
        severity: str,
        confidence: float,
        latitude: float = None,
        longitude: float = None,
        crop: str = None,
        notes: str = None
    ) -> str:
        """
        Add a new detection record with optional geo-location
        
        Returns:
            Detection ID
        """
        detection_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO detections 
            (id, disease_class, severity, confidence, latitude, longitude, timestamp, crop, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (detection_id, disease_class, severity, confidence, latitude, longitude, timestamp, crop, notes))
        
        # Add to sync queue
        cursor.execute("""
            INSERT INTO sync_queue (id, detection_id, created_at)
            VALUES (?, ?, ?)
        """, (str(uuid.uuid4()), detection_id, timestamp))
        
        conn.commit()
        conn.close()
        
        return detection_id
    
    def get_local_detections(self, limit: int = 100) -> List[Dict]:
        """Get recent local detections"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, disease_class, severity, confidence, latitude, longitude, timestamp, crop
            FROM detections
            ORDER BY timestamp DESC
            LIMIT ?
        """, (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        
        detections = []
        for row in rows:
            detections.append({
                "id": row[0],
                "disease_class": row[1],
                "severity": row[2],
                "confidence": row[3],
                "latitude": row[4],
                "longitude": row[5],
                "timestamp": row[6],
                "crop": row[7]
            })
        
        return detections
    
    def get_pending_sync(self) -> List[Dict]:
        """Get detections pending sync"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT d.id, d.disease_class, d.severity, d.confidence, 
                   d.latitude, d.longitude, d.timestamp, d.crop
            FROM detections d
            JOIN sync_queue sq ON d.id = sq.detection_id
            WHERE d.synced = 0
            ORDER BY d.timestamp ASC
        """)
        
        rows = cursor.fetchall()
        conn.close()
        
        pending = []
        for row in rows:
            pending.append({
                "id": row[0],
                "disease_class": row[1],
                "severity": row[2],
                "confidence": row[3],
                "latitude": row[4],
                "longitude": row[5],
                "timestamp": row[6],
                "crop": row[7]
            })
        
        return pending
    
    def mark_synced(self, detection_ids: List[str]):
        """Mark detections as synced"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for detection_id in detection_ids:
            cursor.execute("""
                UPDATE detections SET synced = 1 WHERE id = ?
            """, (detection_id,))
            
            cursor.execute("""
                DELETE FROM sync_queue WHERE detection_id = ?
            """, (detection_id,))
        
        conn.commit()
        conn.close()
    
    def get_heatmap_data(self, days: int = 30) -> List[Dict]:
        """
        Get aggregated data for heat map visualization
        Groups detections by approximate location
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get detections with location from last N days
        cursor.execute("""
            SELECT disease_class, severity, latitude, longitude, COUNT(*) as count
            FROM detections
            WHERE latitude IS NOT NULL 
              AND longitude IS NOT NULL
              AND datetime(timestamp) > datetime('now', ?)
            GROUP BY disease_class, 
                     ROUND(latitude, 2), 
                     ROUND(longitude, 2)
            ORDER BY count DESC
        """, (f'-{days} days',))
        
        rows = cursor.fetchall()
        conn.close()
        
        heatmap_data = []
        for row in rows:
            heatmap_data.append({
                "disease": row[0],
                "severity": row[1],
                "latitude": row[2],
                "longitude": row[3],
                "count": row[4],
                "intensity": min(row[4] / 10, 1.0)  # Normalize intensity
            })
        
        return heatmap_data
    
    def get_statistics(self) -> Dict:
        """Get detection statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Total detections
        cursor.execute("SELECT COUNT(*) FROM detections")
        total = cursor.fetchone()[0]
        
        # By severity
        cursor.execute("""
            SELECT severity, COUNT(*) 
            FROM detections 
            GROUP BY severity
        """)
        by_severity = dict(cursor.fetchall())
        
        # By disease
        cursor.execute("""
            SELECT disease_class, COUNT(*) 
            FROM detections 
            GROUP BY disease_class
            ORDER BY COUNT(*) DESC
        """)
        by_disease = dict(cursor.fetchall())
        
        # Pending sync
        cursor.execute("SELECT COUNT(*) FROM sync_queue")
        pending_sync = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            "total_detections": total,
            "by_severity": by_severity,
            "by_disease": by_disease,
            "pending_sync": pending_sync
        }
    
    def export_for_sync(self) -> str:
        """Export pending data as JSON for sync"""
        pending = self.get_pending_sync()
        return json.dumps({
            "detections": pending,
            "exported_at": datetime.now().isoformat(),
            "count": len(pending)
        }, indent=2)


# Demo usage
if __name__ == "__main__":
    tracker = GeoTracker()
    
    print("🌍 Pocket Agronomist - Geo Tracker")
    print("=" * 40)
    
    # Add sample detection
    detection_id = tracker.add_detection(
        disease_class="Tomato_Early_Blight",
        severity="Medium",
        confidence=0.87,
        latitude=12.9716,
        longitude=77.5946,
        crop="Tomato"
    )
    print(f"✓ Added detection: {detection_id}")
    
    # Get statistics
    stats = tracker.get_statistics()
    print(f"\n📊 Statistics:")
    print(f"   Total detections: {stats['total_detections']}")
    print(f"   Pending sync: {stats['pending_sync']}")
    
    # Get heatmap data
    heatmap = tracker.get_heatmap_data()
    print(f"\n🗺️ Heat map points: {len(heatmap)}")
