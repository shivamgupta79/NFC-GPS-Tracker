# Requirements Document

## Introduction

This document specifies the requirements for converting an existing Node.js-based NFC tracking application to a Python Streamlit application. The system SHALL enable users to track NFC tag scans with GPS coordinates, visualize data on interactive maps, and export tracking data in multiple formats. The Streamlit application SHALL maintain feature parity with the existing Node.js implementation while leveraging Streamlit's capabilities for rapid deployment and interactive data visualization.

## Glossary

- **NFC_Scanner**: The web-based interface that reads NFC tags using the Web NFC API
- **Streamlit_App**: The Python-based web application built using the Streamlit framework
- **Tag_UID**: Unique identifier associated with each NFC tag
- **Scan_Event**: A record containing tag_uid, device, source, coordinates, and timestamp
- **Location_Event**: A record containing device identifier, GPS coordinates, and timestamp
- **SQLite_Database**: The local database file storing scan and location events
- **Dashboard_View**: The main interface displaying statistics, recent scans, and interactive map
- **Export_Module**: Component responsible for generating CSV and Excel files

## Requirements

### Requirement 1

**User Story:** As a user, I want to view real-time NFC scan data in a dashboard, so that I can monitor tag scanning activity as it happens.

#### Acceptance Criteria

1. WHEN the Streamlit_App loads THEN the system SHALL display a dashboard with current statistics including unique tag count, total events, and location count
2. WHEN new scan data is available THEN the Streamlit_App SHALL refresh and display the updated information
3. WHEN displaying scan events THEN the system SHALL show tag_uid, device, source, coordinates, and timestamp for each event
4. WHEN the dashboard loads THEN the system SHALL retrieve all scan events from the SQLite_Database ordered by most recent first
5. WHEN statistics are calculated THEN the system SHALL count unique Tag_UIDs and total Scan_Events accurately

### Requirement 2

**User Story:** As a user, I want to visualize NFC scan locations on an interactive map, so that I can see where tags were scanned geographically.

#### Acceptance Criteria

1. WHEN scan events contain valid GPS coordinates THEN the system SHALL display markers on an interactive map
2. WHEN a user clicks a map marker THEN the system SHALL display a popup with Tag_UID, device, and timestamp information
3. WHEN multiple scans exist THEN the system SHALL automatically fit the map bounds to show all markers
4. WHEN scan events lack GPS coordinates THEN the system SHALL exclude those events from map visualization
5. WHEN the map loads THEN the system SHALL use a mapping library compatible with Streamlit

### Requirement 3

**User Story:** As a user, I want to search and filter scan data, so that I can find specific tags or events quickly.

#### Acceptance Criteria

1. WHEN a user enters text in the search field THEN the system SHALL filter events matching Tag_UID, device, or source
2. WHEN a user selects a device filter THEN the system SHALL display only events from that device
3. WHEN a user selects a source filter THEN the system SHALL display only events from that source
4. WHEN filters are applied THEN the system SHALL update the displayed event count and table contents
5. WHEN search or filter values change THEN the system SHALL reset pagination to the first page

### Requirement 4

**User Story:** As a user, I want to export scan data to CSV and Excel formats, so that I can analyze the data in external tools.

#### Acceptance Criteria

1. WHEN a user clicks the CSV export button THEN the system SHALL generate a CSV file containing all scan events
2. WHEN a user clicks the Excel export button THEN the system SHALL generate an XLSX file containing all scan events
3. WHEN exporting data THEN the system SHALL include columns for id, tag_uid, device, source, lat, lon, timestamp, and scan_ts
4. WHEN export files are generated THEN the system SHALL provide a download link or button to the user
5. WHEN exporting THEN the system SHALL handle null or missing coordinate values appropriately

### Requirement 5

**User Story:** As a user, I want to receive NFC scan data from mobile devices, so that I can track tags scanned in the field.

#### Acceptance Criteria

1. WHEN the NFC_Scanner sends scan data via HTTP POST THEN the Streamlit_App SHALL accept and store the data
2. WHEN scan data is received THEN the system SHALL validate that tag_uid is present in the payload
3. WHEN scan data is received THEN the system SHALL extract device, source, lat, lon, and scan_ts fields
4. WHEN storing scan data THEN the system SHALL insert a new record into the SQLite_Database scans table
5. WHEN scan data is invalid THEN the system SHALL return an appropriate error response

### Requirement 6

**User Story:** As a user, I want to receive location updates from mobile devices, so that I can track device positions over time.

#### Acceptance Criteria

1. WHEN the NFC_Scanner sends location data via HTTP POST THEN the Streamlit_App SHALL accept and store the data
2. WHEN location data is received THEN the system SHALL validate that lat and lon are numeric values
3. WHEN storing location data THEN the system SHALL insert a new record into the SQLite_Database locations table
4. WHEN location data is stored THEN the system SHALL associate it with the device identifier
5. WHEN location data is invalid THEN the system SHALL return an error response with details

### Requirement 7

**User Story:** As a user, I want to maintain the existing NFC scanner web interface, so that mobile devices can continue scanning tags without modification.

#### Acceptance Criteria

1. WHEN the Streamlit_App serves static files THEN the system SHALL provide the nfc.html file at an accessible URL
2. WHEN the NFC_Scanner loads THEN the system SHALL display the scanning interface with start/stop controls
3. WHEN the NFC_Scanner is configured THEN the system SHALL allow users to set the server URL for API endpoints
4. WHEN NFC tags are scanned THEN the NFC_Scanner SHALL send data to the configured API endpoint
5. WHEN the NFC_Scanner sends requests THEN the system SHALL handle CORS appropriately for cross-origin requests

### Requirement 8

**User Story:** As a user, I want to clear all tracking data, so that I can start fresh or remove test data.

#### Acceptance Criteria

1. WHEN a user clicks the clear data button THEN the system SHALL prompt for confirmation
2. WHEN the user confirms data clearing THEN the system SHALL delete all records from the scans table
3. WHEN the user confirms data clearing THEN the system SHALL delete all records from the locations table
4. WHEN data is cleared THEN the system SHALL refresh the dashboard to show empty state
5. WHEN data clearing fails THEN the system SHALL display an error message to the user

### Requirement 9

**User Story:** As a user, I want to paginate through large datasets, so that the interface remains responsive with many scan events.

#### Acceptance Criteria

1. WHEN displaying scan events THEN the system SHALL show a maximum of 50 events per page
2. WHEN multiple pages exist THEN the system SHALL display pagination controls
3. WHEN a user clicks next page THEN the system SHALL display the subsequent 50 events
4. WHEN a user clicks previous page THEN the system SHALL display the prior 50 events
5. WHEN on the first or last page THEN the system SHALL disable the corresponding navigation button

### Requirement 10

**User Story:** As a developer, I want to deploy the application to Streamlit Cloud, so that it can be accessed publicly without managing infrastructure.

#### Acceptance Criteria

1. WHEN the application is structured THEN the system SHALL have a main streamlit_app.py file as the entry point
2. WHEN dependencies are specified THEN the system SHALL include a requirements.txt file with all Python packages
3. WHEN the application uses a database THEN the system SHALL initialize the SQLite_Database with required tables on startup
4. WHEN deployed to Streamlit Cloud THEN the system SHALL handle file persistence appropriately
5. WHEN the application starts THEN the system SHALL create necessary directories and database files if they do not exist
