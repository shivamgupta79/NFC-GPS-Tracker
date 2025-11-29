# Design Document

## Overview

This design document outlines the architecture for converting the existing Node.js NFC tracking application to a Python Streamlit application. The system will maintain feature parity while leveraging Streamlit's reactive programming model and built-in components for rapid development and deployment.

The application will consist of:
- A Streamlit-based web interface for data visualization and interaction
- SQLite database for persistent storage
- REST API endpoints for receiving scan and location data from mobile devices
- Static file serving for the existing NFC scanner HTML interface
- Export functionality for CSV and Excel formats

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Application                     │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Main Dashboard (streamlit_app.py)         │ │
│  │  - Statistics Display                                  │ │
│  │  - Interactive Map                                     │ │
│  │  - Data Table with Search/Filter                      │ │
│  │  - Export Controls                                     │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                 │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              API Endpoints (api.py)                    │ │
│  │  - POST /api/scan                                      │ │
│  │  - POST /api/location                                  │ │
│  │  - POST /api/clear                                     │ │
│  │  - GET /api/events                                     │ │
│  │  - GET /api/locations                                  │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                 │
│  ┌────────────────────────────────────────────────────────┐ │
│  │           Database Layer (database.py)                 │ │
│  │  - Connection Management                               │ │
│  │  - CRUD Operations                                     │ │
│  │  - Schema Initialization                               │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                 │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              SQLite Database (tracker.db)              │ │
│  │  - scans table                                         │ │
│  │  - locations table                                     │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            ▲
                            │ HTTP POST
                            │
                ┌───────────────────────┐
                │   NFC Scanner         │
                │   (nfc.html)          │
                │   - Web NFC API       │
                │   - Geolocation API   │
                └───────────────────────┘
```

### Technology Stack

- **Frontend Framework**: Streamlit (Python)
- **Database**: SQLite3
- **Mapping**: Folium (for interactive maps in Streamlit)
- **Data Export**: pandas (CSV), openpyxl (Excel)
- **API Framework**: Flask (embedded within Streamlit for API endpoints)
- **Deployment**: Streamlit Cloud

## Components and Interfaces

### 1. Main Application (streamlit_app.py)

**Purpose**: Entry point for the Streamlit application, orchestrates UI rendering and user interactions.

**Key Functions**:
- `main()`: Initialize app, render dashboard
- `render_statistics()`: Display key metrics (unique tags, total events, locations)
- `render_map()`: Create and display Folium map with scan markers
- `render_data_table()`: Display paginated, searchable table of scan events
- `handle_export()`: Generate and provide download links for CSV/Excel files
- `apply_filters()`: Filter data based on search query and dropdown selections

**State Management**:
- Use `st.session_state` for pagination, filters, and cached data
- Implement auto-refresh mechanism using `st.rerun()` or time-based triggers

### 2. Database Module (database.py)

**Purpose**: Manage all database operations and schema.

**Key Functions**:
```python
def init_database(db_path: str) -> None:
    """Initialize database with required tables"""

def insert_scan(tag_uid: str, device: str, source: str, 
                lat: float, lon: float, scan_ts: str) -> int:
    """Insert a new scan event, return row ID"""

def insert_location(device: str, lat: float, lon: float, 
                    timestamp: str) -> int:
    """Insert a new location event, return row ID"""

def get_all_scans(limit: int = 200, offset: int = 0) -> List[Dict]:
    """Retrieve scan events with pagination"""

def get_all_locations(limit: int = 100) -> List[Dict]:
    """Retrieve location events"""

def get_unique_tag_count() -> int:
    """Count distinct tag UIDs"""

def get_total_scan_count() -> int:
    """Count total scan events"""

def clear_all_data() -> None:
    """Delete all records from scans and locations tables"""

def get_unique_devices() -> List[str]:
    """Get list of unique device identifiers"""

def get_unique_sources() -> List[str]:
    """Get list of unique source identifiers"""
```

**Database Schema**:
```sql
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tag_uid TEXT NOT NULL,
    device TEXT,
    source TEXT,
    lat REAL,
    lon REAL,
    timestamp TEXT,
    scan_ts TEXT
);

CREATE TABLE IF NOT EXISTS locations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device TEXT,
    lat REAL,
    lon REAL,
    timestamp TEXT
);
```

### 3. API Module (api.py)

**Purpose**: Provide REST API endpoints for mobile NFC scanner to submit data.

**Implementation Approach**: Use Flask alongside Streamlit (run Flask in a separate thread or use Streamlit's experimental API features).

**Endpoints**:

```python
@app.route('/api/scan', methods=['POST'])
def handle_scan():
    """
    Accept NFC scan data
    Expected JSON: {
        "tag_uid": str,
        "device": str,
        "source": str,
        "lat": float | null,
        "lon": float | null,
        "scan_ts": str (ISO timestamp)
    }
    Returns: {"ok": true, "entry": {...}}
    """

@app.route('/api/location', methods=['POST'])
def handle_location():
    """
    Accept location update
    Expected JSON: {
        "device": str,
        "lat": float,
        "lon": float,
        "ts": str (ISO timestamp)
    }
    Returns: {"ok": true, "entry": {...}}
    """

@app.route('/api/events', methods=['GET'])
def get_events():
    """
    Retrieve scan events
    Query params: limit, offset
    Returns: {"ok": true, "events": [...]}
    """

@app.route('/api/locations', methods=['GET'])
def get_locations():
    """
    Retrieve location events
    Query params: limit
    Returns: {"ok": true, "locations": [...]}
    """

@app.route('/api/clear', methods=['POST'])
def clear_data():
    """
    Clear all data
    Returns: {"ok": true, "message": "All data cleared"}
    """
```

### 4. Export Module (export.py)

**Purpose**: Generate downloadable files in CSV and Excel formats.

**Key Functions**:
```python
def generate_csv(scans: List[Dict]) -> bytes:
    """Generate CSV file from scan data"""

def generate_excel(scans: List[Dict]) -> bytes:
    """Generate Excel file from scan data"""
```

### 5. Static Files

**Purpose**: Serve the existing NFC scanner HTML interface.

**Files**:
- `static/nfc.html`: The NFC scanner interface (copied from public/nfc.html)
- Served via Streamlit's static file serving or Flask

## Data Models

### Scan Event
```python
@dataclass
class ScanEvent:
    id: int
    tag_uid: str
    device: str
    source: str
    lat: Optional[float]
    lon: Optional[float]
    timestamp: str  # ISO 8601 format
    scan_ts: str    # ISO 8601 format
```

### Location Event
```python
@dataclass
class LocationEvent:
    id: int
    device: str
    lat: float
    lon: float
    timestamp: str  # ISO 8601 format
```

### Statistics
```python
@dataclass
class DashboardStats:
    unique_tags: int
    total_events: int
    total_locations: int
    recent_scans: List[ScanEvent]
    recent_locations: List[LocationEvent]
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Acceptance Criteria Testing Prework

1.1 WHEN the Streamlit_App loads THEN the system SHALL display a dashboard with current statistics including unique tag count, total events, and location count
Thoughts: This is about the initial state of the UI when loaded. We can test that when the app initializes, the statistics are calculated correctly from the database.
Testable: yes - property

1.2 WHEN new scan data is available THEN the Streamlit_App SHALL refresh and display the updated information
Thoughts: This is about UI responsiveness. In Streamlit, this happens automatically through reruns, but we can test that the data retrieval functions return updated data after inserts.
Testable: yes - property

1.3 WHEN displaying scan events THEN the system SHALL show tag_uid, device, source, coordinates, and timestamp for each event
Thoughts: This is about data completeness in the display. We can test that the data structure returned contains all required fields.
Testable: yes - property

1.4 WHEN the dashboard loads THEN the system SHALL retrieve all scan events from the SQLite_Database ordered by most recent first
Thoughts: This is about query ordering. We can test that the returned list is sorted by timestamp in descending order.
Testable: yes - property

1.5 WHEN statistics are calculated THEN the system SHALL count unique Tag_UIDs and total Scan_Events accurately
Thoughts: This is about calculation correctness. We can test that the count functions return accurate values matching the database state.
Testable: yes - property

2.1 WHEN scan events contain valid GPS coordinates THEN the system SHALL display markers on an interactive map
Thoughts: This is about conditional rendering based on data. We can test that the marker generation function only creates markers for events with non-null coordinates.
Testable: yes - property

2.2 WHEN a user clicks a map marker THEN the system SHALL display a popup with Tag_UID, device, and timestamp information
Thoughts: This is about UI interaction behavior. We can test that the popup content generation includes all required fields.
Testable: yes - property

2.3 WHEN multiple scans exist THEN the system SHALL automatically fit the map bounds to show all markers
Thoughts: This is about map viewport calculation. We can test that the bounds calculation includes all valid coordinate pairs.
Testable: yes - property

2.4 WHEN scan events lack GPS coordinates THEN the system SHALL exclude those events from map visualization
Thoughts: This is the inverse of 2.1. We can test that events with null coordinates are filtered out before marker generation.
Testable: yes - property

2.5 WHEN the map loads THEN the system SHALL use a mapping library compatible with Streamlit
Thoughts: This is an implementation detail, not a functional requirement.
Testable: no

3.1 WHEN a user enters text in the search field THEN the system SHALL filter events matching Tag_UID, device, or source
Thoughts: This is about search functionality. We can test that the filter function correctly matches substrings in the specified fields.
Testable: yes - property

3.2 WHEN a user selects a device filter THEN the system SHALL display only events from that device
Thoughts: This is about filtering by exact match. We can test that the filter function returns only events with the specified device.
Testable: yes - property

3.3 WHEN a user selects a source filter THEN the system SHALL display only events from that source
Thoughts: Similar to 3.2, testing exact match filtering on source field.
Testable: yes - property

3.4 WHEN filters are applied THEN the system SHALL update the displayed event count and table contents
Thoughts: This is about UI consistency. We can test that the count matches the length of the filtered results.
Testable: yes - property

3.5 WHEN search or filter values change THEN the system SHALL reset pagination to the first page
Thoughts: This is about pagination state management. We can test that the page number is reset when filters change.
Testable: yes - property

4.1 WHEN a user clicks the CSV export button THEN the system SHALL generate a CSV file containing all scan events
Thoughts: This is about export completeness. We can test that the generated CSV contains all rows from the database.
Testable: yes - property

4.2 WHEN a user clicks the Excel export button THEN the system SHALL generate an XLSX file containing all scan events
Thoughts: Similar to 4.1, testing Excel export completeness.
Testable: yes - property

4.3 WHEN exporting data THEN the system SHALL include columns for id, tag_uid, device, source, lat, lon, timestamp, and scan_ts
Thoughts: This is about export schema. We can test that the exported file has all required columns.
Testable: yes - property

4.4 WHEN export files are generated THEN the system SHALL provide a download link or button to the user
Thoughts: This is about UI behavior in Streamlit, which is handled by st.download_button.
Testable: no

4.5 WHEN exporting THEN the system SHALL handle null or missing coordinate values appropriately
Thoughts: This is about data handling. We can test that null values are represented correctly in the export (e.g., empty strings or "null").
Testable: yes - property

5.1 WHEN the NFC_Scanner sends scan data via HTTP POST THEN the Streamlit_App SHALL accept and store the data
Thoughts: This is about API endpoint behavior. We can test that a POST request with valid data results in a database insert.
Testable: yes - property

5.2 WHEN scan data is received THEN the system SHALL validate that tag_uid is present in the payload
Thoughts: This is about input validation. We can test that requests without tag_uid are rejected.
Testable: yes - property

5.3 WHEN scan data is received THEN the system SHALL extract device, source, lat, lon, and scan_ts fields
Thoughts: This is about data extraction. We can test that all fields are correctly extracted from the request payload.
Testable: yes - property

5.4 WHEN storing scan data THEN the system SHALL insert a new record into the SQLite_Database scans table
Thoughts: This is about database persistence. We can test that after handling a request, a new row exists in the database.
Testable: yes - property

5.5 WHEN scan data is invalid THEN the system SHALL return an appropriate error response
Thoughts: This is about error handling. We can test that invalid requests return 400-level status codes.
Testable: yes - property

6.1 WHEN the NFC_Scanner sends location data via HTTP POST THEN the Streamlit_App SHALL accept and store the data
Thoughts: Similar to 5.1, testing location endpoint persistence.
Testable: yes - property

6.2 WHEN location data is received THEN the system SHALL validate that lat and lon are numeric values
Thoughts: This is about type validation. We can test that non-numeric lat/lon values are rejected.
Testable: yes - property

6.3 WHEN storing location data THEN the system SHALL insert a new record into the SQLite_Database locations table
Thoughts: Similar to 5.4, testing database persistence for locations.
Testable: yes - property

6.4 WHEN location data is stored THEN the system SHALL associate it with the device identifier
Thoughts: This is about data integrity. We can test that the stored record contains the correct device identifier.
Testable: yes - property

6.5 WHEN location data is invalid THEN the system SHALL return an error response with details
Thoughts: Similar to 5.5, testing error handling for location endpoint.
Testable: yes - property

7.1 WHEN the Streamlit_App serves static files THEN the system SHALL provide the nfc.html file at an accessible URL
Thoughts: This is about file serving. We can test that a GET request to the static file URL returns the HTML content.
Testable: yes - example

7.2 WHEN the NFC_Scanner loads THEN the system SHALL display the scanning interface with start/stop controls
Thoughts: This is about HTML content, which is already implemented and doesn't change.
Testable: no

7.3 WHEN the NFC_Scanner is configured THEN the system SHALL allow users to set the server URL for API endpoints
Thoughts: This is about the HTML interface behavior, which is client-side and unchanged.
Testable: no

7.4 WHEN NFC tags are scanned THEN the NFC_Scanner SHALL send data to the configured API endpoint
Thoughts: This is about client-side behavior, which is unchanged from the original implementation.
Testable: no

7.5 WHEN the NFC_Scanner sends requests THEN the system SHALL handle CORS appropriately for cross-origin requests
Thoughts: This is about HTTP headers. We can test that the API responses include appropriate CORS headers.
Testable: yes - property

8.1 WHEN a user clicks the clear data button THEN the system SHALL prompt for confirmation
Thoughts: This is about UI behavior in Streamlit, handled by st.button and conditional logic.
Testable: no

8.2 WHEN the user confirms data clearing THEN the system SHALL delete all records from the scans table
Thoughts: This is about database operations. We can test that after clearing, the scans table is empty.
Testable: yes - property

8.3 WHEN the user confirms data clearing THEN the system SHALL delete all records from the locations table
Thoughts: Similar to 8.2, testing locations table clearing.
Testable: yes - property

8.4 WHEN data is cleared THEN the system SHALL refresh the dashboard to show empty state
Thoughts: This is about UI state, which happens automatically in Streamlit through rerun.
Testable: no

8.5 WHEN data clearing fails THEN the system SHALL display an error message to the user
Thoughts: This is about error handling UI, which is implementation-specific.
Testable: no

9.1 WHEN displaying scan events THEN the system SHALL show a maximum of 50 events per page
Thoughts: This is about pagination limits. We can test that the paginated results never exceed 50 items.
Testable: yes - property

9.2 WHEN multiple pages exist THEN the system SHALL display pagination controls
Thoughts: This is about UI rendering, which is implementation-specific.
Testable: no

9.3 WHEN a user clicks next page THEN the system SHALL display the subsequent 50 events
Thoughts: This is about pagination offset calculation. We can test that the offset increases correctly.
Testable: yes - property

9.4 WHEN a user clicks previous page THEN the system SHALL display the prior 50 events
Thoughts: Similar to 9.3, testing offset decrease.
Testable: yes - property

9.5 WHEN on the first or last page THEN the system SHALL disable the corresponding navigation button
Thoughts: This is about UI state, which is implementation-specific.
Testable: no

10.1 WHEN the application is structured THEN the system SHALL have a main streamlit_app.py file as the entry point
Thoughts: This is about project structure, not functional behavior.
Testable: no

10.2 WHEN dependencies are specified THEN the system SHALL include a requirements.txt file with all Python packages
Thoughts: This is about project configuration, not functional behavior.
Testable: no

10.3 WHEN the application uses a database THEN the system SHALL initialize the SQLite_Database with required tables on startup
Thoughts: This is about initialization. We can test that after init_database is called, the required tables exist.
Testable: yes - property

10.4 WHEN deployed to Streamlit Cloud THEN the system SHALL handle file persistence appropriately
Thoughts: This is about deployment environment behavior, which is external to the application.
Testable: no

10.5 WHEN the application starts THEN the system SHALL create necessary directories and database files if they do not exist
Thoughts: This is about filesystem initialization. We can test that the init function creates missing directories and files.
Testable: yes - property

### Property Reflection

After reviewing all testable properties, I've identified the following consolidations:

- Properties 2.1 and 2.4 are complementary (include vs exclude based on coordinates) and can be combined into a single property about coordinate filtering
- Properties 3.2 and 3.3 are identical in logic (exact match filtering) and can be combined into a single property about exact match filtering
- Properties 5.1 and 5.4 both test database persistence for scans and can be combined
- Properties 6.1 and 6.3 both test database persistence for locations and can be combined
- Properties 8.2 and 8.3 both test data clearing and can be combined into a single property
- Properties 9.3 and 9.4 both test pagination offset calculation and can be combined

### Correctness Properties

Property 1: Dashboard statistics accuracy
*For any* database state, the displayed statistics (unique tag count, total event count, location count) should match the actual counts in the database
**Validates: Requirements 1.1, 1.5**

Property 2: Scan event data completeness
*For any* scan event retrieved from the database, the returned data structure should contain all required fields (tag_uid, device, source, lat, lon, timestamp, scan_ts)
**Validates: Requirements 1.3**

Property 3: Scan event ordering
*For any* query to retrieve scan events, the results should be ordered by timestamp in descending order (most recent first)
**Validates: Requirements 1.4**

Property 4: Data refresh consistency
*For any* database insert operation, subsequent queries should return the updated data including the new record
**Validates: Requirements 1.2**

Property 5: Map marker coordinate filtering
*For any* list of scan events, only events with non-null lat and lon values should generate map markers, and all events with null coordinates should be excluded
**Validates: Requirements 2.1, 2.4**

Property 6: Map marker popup completeness
*For any* scan event with valid coordinates, the generated map marker popup should contain tag_uid, device, and timestamp information
**Validates: Requirements 2.2**

Property 7: Map bounds calculation
*For any* set of scan events with valid coordinates, the map bounds should encompass all coordinate pairs
**Validates: Requirements 2.3**

Property 8: Search filter matching
*For any* search query string and list of scan events, the filtered results should only include events where the query matches (case-insensitive substring) in tag_uid, device, or source fields
**Validates: Requirements 3.1**

Property 9: Exact match filtering
*For any* filter value (device or source) and list of scan events, the filtered results should only include events with exact matches to the filter value
**Validates: Requirements 3.2, 3.3**

Property 10: Filter count consistency
*For any* filtered result set, the displayed count should equal the number of items in the filtered list
**Validates: Requirements 3.4**

Property 11: Pagination reset on filter change
*For any* change to search or filter values, the pagination state should reset to page 1
**Validates: Requirements 3.5**

Property 12: Export data completeness
*For any* export operation (CSV or Excel), the generated file should contain all scan events from the database
**Validates: Requirements 4.1, 4.2**

Property 13: Export schema completeness
*For any* exported file, the columns should include id, tag_uid, device, source, lat, lon, timestamp, and scan_ts
**Validates: Requirements 4.3**

Property 14: Export null handling
*For any* scan event with null coordinate values, the exported representation should handle nulls appropriately (empty string or explicit null marker)
**Validates: Requirements 4.5**

Property 15: Scan API persistence
*For any* valid POST request to /api/scan with tag_uid present, a new record should be inserted into the scans table with all provided fields
**Validates: Requirements 5.1, 5.4**

Property 16: Scan API validation
*For any* POST request to /api/scan without tag_uid, the response should be an error with 400-level status code
**Validates: Requirements 5.2, 5.5**

Property 17: Scan API field extraction
*For any* valid POST request to /api/scan, all provided fields (device, source, lat, lon, scan_ts) should be correctly extracted and stored
**Validates: Requirements 5.3**

Property 18: Location API persistence
*For any* valid POST request to /api/location with numeric lat and lon, a new record should be inserted into the locations table with the correct device identifier
**Validates: Requirements 6.1, 6.3, 6.4**

Property 19: Location API validation
*For any* POST request to /api/location with non-numeric lat or lon, the response should be an error with 400-level status code and details
**Validates: Requirements 6.2, 6.5**

Property 20: CORS header presence
*For any* API response, the headers should include appropriate CORS headers to allow cross-origin requests
**Validates: Requirements 7.5**

Property 21: Data clearing completeness
*For any* clear data operation, both the scans and locations tables should be empty after completion
**Validates: Requirements 8.2, 8.3**

Property 22: Pagination page size limit
*For any* paginated query, the number of returned items should not exceed 50
**Validates: Requirements 9.1**

Property 23: Pagination offset calculation
*For any* page navigation (next or previous), the offset should be calculated correctly as (page_number - 1) * page_size
**Validates: Requirements 9.3, 9.4**

Property 24: Database initialization
*For any* call to init_database, the scans and locations tables should exist after completion
**Validates: Requirements 10.3**

Property 25: Directory and file creation
*For any* application startup, if the data directory or database file does not exist, they should be created
**Validates: Requirements 10.5**

## Error Handling

### Database Errors
- Connection failures: Log error, display user-friendly message in Streamlit
- Query failures: Catch exceptions, return empty results or default values
- Schema errors: Validate schema on startup, recreate if necessary

### API Errors
- Invalid JSON: Return 400 Bad Request with error details
- Missing required fields: Return 400 Bad Request with specific field errors
- Database write failures: Return 500 Internal Server Error
- Type validation errors: Return 400 Bad Request with type error details

### File System Errors
- Database file creation failures: Log error, attempt to use in-memory database as fallback
- Export file generation failures: Display error message to user, log details

### Input Validation
- Validate all user inputs before processing
- Sanitize search queries to prevent SQL injection
- Validate coordinate values are within valid ranges (-90 to 90 for lat, -180 to 180 for lon)

## Testing Strategy

### Unit Testing

Unit tests will verify specific functionality of individual components:

- Database functions: Test CRUD operations with known inputs
- Filter functions: Test search and filter logic with sample data
- Export functions: Test CSV and Excel generation with sample data
- API endpoint handlers: Test request parsing and response formatting
- Validation functions: Test input validation with valid and invalid inputs

### Property-Based Testing

Property-based tests will verify universal properties across many inputs using the Hypothesis library for Python:

- Configure each property test to run a minimum of 100 iterations
- Each property test must be tagged with a comment referencing the design document property
- Tag format: `# Feature: streamlit-nfc-conversion, Property {number}: {property_text}`
- Generate random scan events, location events, and API requests
- Test properties hold across all generated inputs

**Property Testing Library**: Hypothesis (Python)

**Example Property Test Structure**:
```python
from hypothesis import given, strategies as st

# Feature: streamlit-nfc-conversion, Property 1: Dashboard statistics accuracy
@given(st.lists(st.builds(ScanEvent, ...)))
def test_statistics_accuracy(scan_events):
    # Insert scan events into database
    # Calculate statistics
    # Assert statistics match actual database counts
    pass
```

### Integration Testing

- Test end-to-end flow: API request → database storage → UI display
- Test export flow: database query → file generation → download
- Test filter flow: user input → data filtering → display update

### Manual Testing

- Test NFC scanner HTML interface with actual mobile device
- Test map visualization with various coordinate sets
- Test UI responsiveness and layout on different screen sizes
- Test deployment on Streamlit Cloud

## Deployment Considerations

### Streamlit Cloud Deployment

- **Entry Point**: streamlit_app.py
- **Dependencies**: requirements.txt with all Python packages
- **Database**: SQLite file will be ephemeral on Streamlit Cloud (resets on app restart)
- **Alternative**: Consider using Streamlit Cloud's persistent storage or external database for production
- **Static Files**: Place nfc.html in a static/ directory and configure Streamlit to serve it

### Configuration

- Use environment variables for configurable settings (database path, API port)
- Provide sensible defaults for local development
- Document deployment steps in README.md

### Performance Optimization

- Cache database queries using `@st.cache_data`
- Limit query result sizes with pagination
- Use database indexes on frequently queried columns (tag_uid, device, timestamp)
- Lazy load map markers for large datasets

## File Structure

```
streamlit-nfc-app/
├── streamlit_app.py          # Main Streamlit application
├── database.py                # Database operations
├── api.py                     # Flask API endpoints
├── export.py                  # Export functionality
├── requirements.txt           # Python dependencies
├── README.md                  # Documentation
├── data/                      # Database directory
│   └── tracker.db            # SQLite database
├── static/                    # Static files
│   └── nfc.html              # NFC scanner interface
└── tests/                     # Test files
    ├── test_database.py
    ├── test_api.py
    ├── test_export.py
    └── test_properties.py    # Property-based tests
```
