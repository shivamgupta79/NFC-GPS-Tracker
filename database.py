"""
Database module for NFC tracking application.
Handles SQLite database operations including schema initialization and CRUD operations.
"""

import sqlite3
import os
from typing import List, Dict, Optional
from datetime import datetime


DB_PATH = os.path.join("data", "tracker.db")


def init_database(db_path: str = DB_PATH) -> None:
    """
    Initialize database with required tables.
    Creates data directory if it doesn't exist.
    """
    # Create data directory if it doesn't exist
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create scans table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tag_uid TEXT NOT NULL,
            device TEXT,
            source TEXT,
            lat REAL,
            lon REAL,
            timestamp TEXT,
            scan_ts TEXT
        )
    """)
    
    # Create locations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device TEXT,
            lat REAL,
            lon REAL,
            timestamp TEXT
        )
    """)
    
    conn.commit()
    conn.close()


def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    """Get database connection with row factory."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def insert_scan(
    tag_uid: str,
    device: str = "unknown",
    source: str = "unknown",
    lat: Optional[float] = None,
    lon: Optional[float] = None,
    scan_ts: Optional[str] = None,
    db_path: str = DB_PATH
) -> int:
    """
    Insert a new scan event.
    Returns the row ID of the inserted record.
    """
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    timestamp = datetime.utcnow().isoformat()
    if scan_ts is None:
        scan_ts = timestamp
    
    cursor.execute("""
        INSERT INTO scans (tag_uid, device, source, lat, lon, timestamp, scan_ts)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (tag_uid, device, source, lat, lon, timestamp, scan_ts))
    
    row_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return row_id


def insert_location(
    device: str,
    lat: float,
    lon: float,
    timestamp: Optional[str] = None,
    db_path: str = DB_PATH
) -> int:
    """
    Insert a new location event.
    Returns the row ID of the inserted record.
    """
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    if timestamp is None:
        timestamp = datetime.utcnow().isoformat()
    
    cursor.execute("""
        INSERT INTO locations (device, lat, lon, timestamp)
        VALUES (?, ?, ?, ?)
    """, (device, lat, lon, timestamp))
    
    row_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return row_id


def get_all_scans(limit: int = 200, offset: int = 0, db_path: str = DB_PATH) -> List[Dict]:
    """
    Retrieve scan events with pagination, ordered by most recent first.
    """
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM scans
        ORDER BY id DESC
        LIMIT ? OFFSET ?
    """, (limit, offset))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


def get_all_locations(limit: int = 100, db_path: str = DB_PATH) -> List[Dict]:
    """Retrieve location events."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM locations
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


def get_unique_tag_count(db_path: str = DB_PATH) -> int:
    """Count distinct tag UIDs."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(DISTINCT tag_uid) FROM scans")
    count = cursor.fetchone()[0]
    
    conn.close()
    return count


def get_total_scan_count(db_path: str = DB_PATH) -> int:
    """Count total scan events."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM scans")
    count = cursor.fetchone()[0]
    
    conn.close()
    return count


def get_location_count(db_path: str = DB_PATH) -> int:
    """Count total location events."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM locations")
    count = cursor.fetchone()[0]
    
    conn.close()
    return count


def clear_all_data(db_path: str = DB_PATH) -> None:
    """Delete all records from scans and locations tables."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM scans")
    cursor.execute("DELETE FROM locations")
    
    conn.commit()
    conn.close()


def get_unique_devices(db_path: str = DB_PATH) -> List[str]:
    """Get list of unique device identifiers."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT device FROM scans WHERE device IS NOT NULL ORDER BY device")
    devices = [row[0] for row in cursor.fetchall()]
    
    conn.close()
    return devices


def get_unique_sources(db_path: str = DB_PATH) -> List[str]:
    """Get list of unique source identifiers."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT source FROM scans WHERE source IS NOT NULL ORDER BY source")
    sources = [row[0] for row in cursor.fetchall()]
    
    conn.close()
    return sources
