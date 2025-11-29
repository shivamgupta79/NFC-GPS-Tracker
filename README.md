# NFC Tracking Application - Streamlit Version

## Overview

This is a Python Streamlit application for tracking NFC tag scans with GPS coordinates. It provides an interactive dashboard for visualizing scan data, managing devices, and exporting tracking information.

## Features

- 📊 Real-time dashboard with statistics
- 🗺️ Interactive map visualization with Folium
- 🔍 Search and filter scan events
- 📥 Export data to CSV and Excel formats
- 📱 Mobile NFC scanner interface
- 🌐 REST API for receiving scan and location data
- 💾 SQLite database for persistent storage

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py
```

The application will be available at:
- **Dashboard**: `http://localhost:8501`
- **API**: `http://localhost:5000`
- **NFC Scanner**: `http://localhost:8501/static/nfc.html`

### Streamlit Cloud Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

**Quick Steps**:
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Set main file to `streamlit_app.py`
5. Deploy!

Your app will be live at: `https://your-app-name.streamlit.app`

## Project Structure

```
.
├── streamlit_app.py      # Main Streamlit application
├── database.py           # Database operations
├── api.py                # Flask API endpoints
├── export.py             # CSV/Excel export functionality
├── requirements.txt      # Python dependencies
├── data/                 # SQLite database storage
│   └── tracker.db
├── static/               # Static files (NFC scanner HTML)
│   └── nfc.html
└── tests/                # Test files
    ├── test_database.py
    ├── test_api.py
    └── test_export.py
```

## API Endpoints

- `POST /api/scan` - Submit NFC scan data
- `POST /api/location` - Submit location update
- `GET /api/events` - Retrieve scan events
- `GET /api/locations` - Retrieve location events
- `POST /api/clear` - Clear all data

## Mobile NFC Scanner

Access the NFC scanner interface at `/static/nfc.html` to scan NFC tags using your mobile device's Web NFC API (Chrome on Android).

## Database Schema

### scans table
- id (INTEGER PRIMARY KEY)
- tag_uid (TEXT)
- device (TEXT)
- source (TEXT)
- lat (REAL)
- lon (REAL)
- timestamp (TEXT)
- scan_ts (TEXT)

### locations table
- id (INTEGER PRIMARY KEY)
- device (TEXT)
- lat (REAL)
- lon (REAL)
- timestamp (TEXT)

## Testing

Run tests with pytest:

```bash
pytest tests/
```

## License

ISC
