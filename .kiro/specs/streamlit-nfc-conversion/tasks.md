# Implementation Plan

- [x] 1. Set up project structure and dependencies



  - Create streamlit-nfc-app directory with required subdirectories (data/, static/, tests/)
  - Create requirements.txt with all necessary Python packages (streamlit, pandas, folium, openpyxl, flask, hypothesis, pytest)
  - Create README.md with project description and setup instructions
  - _Requirements: 10.1, 10.2_

- [ ] 2. Implement database module
  - [x] 2.1 Create database.py with connection management and schema initialization



    - Implement init_database() function to create tables if they don't exist
    - Implement get_connection() function for database connections
    - Add directory creation logic for data/ folder
    - _Requirements: 10.3, 10.5_

  - [ ]* 2.2 Write property test for database initialization
    - **Property 24: Database initialization**
    - **Validates: Requirements 10.3**

  - [ ]* 2.3 Write property test for directory creation
    - **Property 25: Directory and file creation**
    - **Validates: Requirements 10.5**

  - [ ] 2.4 Implement scan data operations
    - Implement insert_scan() function
    - Implement get_all_scans() function with pagination
    - Implement get_unique_tag_count() function
    - Implement get_total_scan_count() function
    - _Requirements: 1.1, 1.4, 1.5, 5.4_

  - [ ]* 2.5 Write property test for scan event data completeness
    - **Property 2: Scan event data completeness**
    - **Validates: Requirements 1.3**

  - [ ]* 2.6 Write property test for scan event ordering
    - **Property 3: Scan event ordering**
    - **Validates: Requirements 1.4**

  - [ ]* 2.7 Write property test for data refresh consistency
    - **Property 4: Data refresh consistency**
    - **Validates: Requirements 1.2**

  - [ ] 2.8 Implement location data operations
    - Implement insert_location() function
    - Implement get_all_locations() function
    - Implement get_location_count() function
    - _Requirements: 6.3, 6.4_

  - [ ] 2.9 Implement utility functions
    - Implement clear_all_data() function
    - Implement get_unique_devices() function
    - Implement get_unique_sources() function
    - _Requirements: 3.2, 3.3, 8.2, 8.3_

  - [ ]* 2.10 Write property test for data clearing completeness
    - **Property 21: Data clearing completeness**
    - **Validates: Requirements 8.2, 8.3**

- [-] 3. Implement API endpoints with Flask

  - [x] 3.1 Create api.py with Flask app initialization

    - Set up Flask app with CORS support
    - Configure routes for all API endpoints
    - _Requirements: 5.1, 6.1, 7.5_

  - [ ]* 3.2 Write property test for CORS header presence
    - **Property 20: CORS header presence**
    - **Validates: Requirements 7.5**

  - [ ] 3.3 Implement /api/scan endpoint
    - Parse JSON request body
    - Validate tag_uid presence
    - Extract all fields (device, source, lat, lon, scan_ts)
    - Call database insert_scan() function
    - Return JSON response with success/error
    - _Requirements: 5.1, 5.2, 5.3, 5.4, 5.5_

  - [ ]* 3.4 Write property test for scan API persistence
    - **Property 15: Scan API persistence**
    - **Validates: Requirements 5.1, 5.4**

  - [ ]* 3.5 Write property test for scan API validation
    - **Property 16: Scan API validation**
    - **Validates: Requirements 5.2, 5.5**

  - [ ]* 3.6 Write property test for scan API field extraction
    - **Property 17: Scan API field extraction**
    - **Validates: Requirements 5.3**

  - [ ] 3.7 Implement /api/location endpoint
    - Parse JSON request body
    - Validate lat and lon are numeric
    - Extract device and timestamp fields
    - Call database insert_location() function
    - Return JSON response with success/error
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_

  - [ ]* 3.8 Write property test for location API persistence
    - **Property 18: Location API persistence**
    - **Validates: Requirements 6.1, 6.3, 6.4**

  - [ ]* 3.9 Write property test for location API validation
    - **Property 19: Location API validation**
    - **Validates: Requirements 6.2, 6.5**

  - [ ] 3.10 Implement /api/events and /api/locations endpoints
    - Implement GET /api/events with limit and offset query parameters
    - Implement GET /api/locations with limit query parameter
    - Return JSON responses with data from database
    - _Requirements: 1.4_

  - [ ] 3.11 Implement /api/clear endpoint
    - Call database clear_all_data() function
    - Return JSON response with success message
    - _Requirements: 8.2, 8.3_

  - [ ] 3.12 Run Flask API in separate thread
    - Create function to start Flask app in background thread
    - Ensure thread starts when Streamlit app initializes
    - _Requirements: 5.1, 6.1_

- [x] 4. Implement export functionality


  - [ ] 4.1 Create export.py with CSV and Excel generation
    - Implement generate_csv() function using pandas
    - Implement generate_excel() function using openpyxl
    - Handle null coordinate values appropriately
    - _Requirements: 4.1, 4.2, 4.3, 4.5_

  - [ ]* 4.2 Write property test for export data completeness
    - **Property 12: Export data completeness**
    - **Validates: Requirements 4.1, 4.2**

  - [ ]* 4.3 Write property test for export schema completeness
    - **Property 13: Export schema completeness**
    - **Validates: Requirements 4.3**

  - [ ]* 4.4 Write property test for export null handling
    - **Property 14: Export null handling**
    - **Validates: Requirements 4.5**



- [ ] 5. Implement main Streamlit application
  - [ ] 5.1 Create streamlit_app.py with basic structure
    - Set up page configuration (title, icon, layout)
    - Initialize database on app startup
    - Start Flask API thread
    - _Requirements: 1.1, 10.1_

  - [ ] 5.2 Implement statistics display
    - Create render_statistics() function
    - Query database for unique tags, total events, location count
    - Display metrics using st.metric() or custom layout
    - _Requirements: 1.1, 1.5_

  - [ ]* 5.3 Write property test for dashboard statistics accuracy
    - **Property 1: Dashboard statistics accuracy**
    - **Validates: Requirements 1.1, 1.5**

  - [ ] 5.4 Implement interactive map visualization
    - Create render_map() function using Folium
    - Filter scan events to only those with valid coordinates
    - Generate markers with popups containing tag_uid, device, timestamp
    - Calculate and set map bounds to fit all markers
    - Display map using st_folium or similar component
    - _Requirements: 2.1, 2.2, 2.3, 2.4_

  - [ ]* 5.5 Write property test for map marker coordinate filtering
    - **Property 5: Map marker coordinate filtering**
    - **Validates: Requirements 2.1, 2.4**

  - [ ]* 5.6 Write property test for map marker popup completeness
    - **Property 6: Map marker popup completeness**
    - **Validates: Requirements 2.2**

  - [ ]* 5.7 Write property test for map bounds calculation
    - **Property 7: Map bounds calculation**
    - **Validates: Requirements 2.3**

  - [ ] 5.8 Implement search and filter functionality
    - Create search input using st.text_input()
    - Create device filter dropdown using st.selectbox()
    - Create source filter dropdown using st.selectbox()
    - Implement apply_filters() function to filter scan events
    - Reset pagination to page 1 when filters change
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

  - [ ]* 5.9 Write property test for search filter matching
    - **Property 8: Search filter matching**
    - **Validates: Requirements 3.1**

  - [ ]* 5.10 Write property test for exact match filtering
    - **Property 9: Exact match filtering**
    - **Validates: Requirements 3.2, 3.3**

  - [ ]* 5.11 Write property test for filter count consistency
    - **Property 10: Filter count consistency**
    - **Validates: Requirements 3.4**

  - [ ]* 5.12 Write property test for pagination reset on filter change
    - **Property 11: Pagination reset on filter change**
    - **Validates: Requirements 3.5**

  - [ ] 5.13 Implement data table with pagination
    - Create render_data_table() function
    - Display filtered scan events in table using st.dataframe() or st.table()
    - Implement pagination with page size of 50
    - Add previous/next page buttons
    - Calculate and display current page info
    - _Requirements: 1.3, 9.1, 9.3, 9.4_

  - [ ]* 5.14 Write property test for pagination page size limit
    - **Property 22: Pagination page size limit**
    - **Validates: Requirements 9.1**

  - [ ]* 5.15 Write property test for pagination offset calculation
    - **Property 23: Pagination offset calculation**
    - **Validates: Requirements 9.3, 9.4**

  - [ ] 5.16 Implement export controls
    - Create CSV export button using st.download_button()
    - Create Excel export button using st.download_button()
    - Call export functions to generate file data
    - _Requirements: 4.1, 4.2, 4.4_

  - [ ] 5.17 Implement clear data functionality
    - Create clear data button with confirmation
    - Call API /api/clear endpoint or database function directly
    - Trigger app rerun to refresh display
    - _Requirements: 8.1, 8.2, 8.3, 8.4_

  - [ ] 5.18 Add auto-refresh mechanism
    - Implement periodic data refresh using st.rerun() or time-based triggers


    - Allow users to manually refresh data
    - _Requirements: 1.2_

- [ ] 6. Set up static file serving for NFC scanner
  - [ ] 6.1 Copy nfc.html to static/ directory
    - Copy public/nfc.html from original project
    - Update server URL configuration to point to new API endpoints
    - _Requirements: 7.1, 7.2_

  - [ ] 6.2 Configure static file serving
    - Set up Flask to serve static files from static/ directory
    - Ensure nfc.html is accessible at /static/nfc.html or similar URL
    - Test access to static file
    - _Requirements: 7.1_

- [ ] 7. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 8. Create deployment configuration
  - [ ] 8.1 Finalize requirements.txt
    - List all dependencies with version numbers
    - Test installation in clean environment
    - _Requirements: 10.2_

  - [ ] 8.2 Create .streamlit/config.toml for Streamlit configuration
    - Configure theme and layout settings
    - Set server port and other runtime options
    - _Requirements: 10.1_

  - [ ] 8.3 Document deployment steps
    - Add deployment instructions to README.md
    - Document environment variables and configuration options
    - Include notes about database persistence on Streamlit Cloud
    - _Requirements: 10.4_

- [ ] 9. Final testing and validation
  - [ ] 9.1 Test complete end-to-end flow
    - Test NFC scanner HTML interface sending data to API
    - Verify data appears in Streamlit dashboard
    - Test all filters, search, and pagination
    - Test export functionality
    - Test clear data functionality
    - _Requirements: All_

  - [ ] 9.2 Test deployment on Streamlit Cloud
    - Deploy application to Streamlit Cloud
    - Verify all functionality works in deployed environment
    - Test API endpoints are accessible
    - Test static file serving
    - _Requirements: 10.4_

- [ ] 10. Final Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.
