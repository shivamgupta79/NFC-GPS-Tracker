"""
Flask API module for receiving NFC scan and location data.
Runs in a separate thread alongside Streamlit.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import database as db
from datetime import datetime
import threading


app = Flask(__name__)
CORS(app)  # Enable CORS for all routes


@app.route('/api/scan', methods=['POST'])
def handle_scan():
    """
    Accept NFC scan data.
    Expected JSON: {
        "tag_uid": str,
        "device": str,
        "source": str,
        "lat": float | null,
        "lon": float | null,
        "scan_ts": str (ISO timestamp)
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'tag_uid' not in data:
            return jsonify({
                'ok': False,
                'error': 'Invalid payload: tag_uid is required'
            }), 400
        
        tag_uid = str(data['tag_uid'])
        device = data.get('device', 'unknown')
        source = data.get('source', 'unknown')
        lat = data.get('lat')
        lon = data.get('lon')
        scan_ts = data.get('scan_ts')
        
        # Validate coordinates if provided
        if lat is not None:
            try:
                lat = float(lat)
            except (ValueError, TypeError):
                lat = None
        
        if lon is not None:
            try:
                lon = float(lon)
            except (ValueError, TypeError):
                lon = None
        
        # Insert into database
        row_id = db.insert_scan(tag_uid, device, source, lat, lon, scan_ts)
        
        return jsonify({
            'ok': True,
            'entry': {
                'id': row_id,
                'tag_uid': tag_uid,
                'device': device,
                'source': source,
                'lat': lat,
                'lon': lon,
                'scan_ts': scan_ts or datetime.utcnow().isoformat()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'ok': False,
            'error': 'Server error',
            'details': str(e)
        }), 500


@app.route('/api/location', methods=['POST'])
def handle_location():
    """
    Accept location update.
    Expected JSON: {
        "device": str,
        "lat": float,
        "lon": float,
        "ts": str (ISO timestamp)
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'ok': False,
                'error': 'Invalid payload'
            }), 400
        
        # Validate lat and lon
        try:
            lat = float(data.get('lat'))
            lon = float(data.get('lon'))
        except (ValueError, TypeError):
            return jsonify({
                'ok': False,
                'error': 'lat and lon must be numeric values'
            }), 400
        
        device = data.get('device', 'mobile-web')
        timestamp = data.get('ts')
        
        # Insert into database
        row_id = db.insert_location(device, lat, lon, timestamp)
        
        return jsonify({
            'ok': True,
            'entry': {
                'id': row_id,
                'device': device,
                'lat': lat,
                'lon': lon,
                'timestamp': timestamp or datetime.utcnow().isoformat()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'ok': False,
            'error': 'Server error',
            'details': str(e)
        }), 500


@app.route('/api/events', methods=['GET'])
def get_events():
    """
    Retrieve scan events.
    Query params: limit, offset
    """
    try:
        limit = min(int(request.args.get('limit', 200)), 5000)
        offset = max(int(request.args.get('offset', 0)), 0)
        
        events = db.get_all_scans(limit, offset)
        
        return jsonify({
            'ok': True,
            'events': events
        }), 200
        
    except Exception as e:
        return jsonify({
            'ok': False,
            'error': 'Server error'
        }), 500


@app.route('/api/locations', methods=['GET'])
def get_locations():
    """
    Retrieve location events.
    Query params: limit
    """
    try:
        limit = min(int(request.args.get('limit', 100)), 2000)
        
        locations = db.get_all_locations(limit)
        
        return jsonify({
            'ok': True,
            'locations': locations
        }), 200
        
    except Exception as e:
        return jsonify({
            'ok': False,
            'error': 'Server error'
        }), 500


@app.route('/api/clear', methods=['POST'])
def clear_data():
    """Clear all data from scans and locations tables."""
    try:
        db.clear_all_data()
        
        return jsonify({
            'ok': True,
            'message': 'All data cleared'
        }), 200
        
    except Exception as e:
        return jsonify({
            'ok': False,
            'error': 'Failed to clear data',
            'details': str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'ok': True,
        'status': 'running'
    }), 200


def run_api(port=5000, host='0.0.0.0'):
    """Run Flask API server."""
    app.run(host=host, port=port, debug=False, use_reloader=False)


def start_api_thread(port=5000):
    """Start Flask API in a background thread."""
    api_thread = threading.Thread(target=run_api, args=(port,), daemon=True)
    api_thread.start()
    return api_thread
