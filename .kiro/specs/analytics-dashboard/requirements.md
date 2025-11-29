# Requirements Document

## Introduction

This document specifies the requirements for enhancing the Analytics View in the NFC/GPS Tracker application. The current application has a basic analytics view that shows top devices and sources. This enhancement will transform it into a comprehensive analytics dashboard with visual bars, usage percentages, and data-driven insights to help users understand their tracking data better.

## Glossary

- **Analytics Dashboard**: A dedicated view in the application that displays statistical analysis and visualizations of tracking data
- **Scan Event**: A record of an NFC tag being scanned, including tag UID, device, source, location, and timestamp
- **Device**: The hardware or software client that performed the scan (e.g., "ESP32-01", "mobile-web")
- **Source**: The method or technology used for scanning (e.g., "web-nfc", "esp32-nfc")
- **Usage Percentage**: The proportion of total scans attributed to a specific device or source
- **Visual Bar**: A horizontal bar chart element that represents data proportionally
- **Time-based Analysis**: Statistical breakdown of scan events by time periods (hourly, daily, weekly)
- **Tag Analytics**: Statistical information about individual NFC tags and their scan patterns

## Requirements

### Requirement 1

**User Story:** As a user, I want to view comprehensive device analytics with visual bars and percentages, so that I can quickly understand which devices are most active in my tracking system.

#### Acceptance Criteria

1. WHEN the user navigates to the Analytics view THEN the system SHALL display a "Top Devices" section with usage statistics
2. WHEN displaying device statistics THEN the system SHALL show each device name, scan count, and usage percentage
3. WHEN displaying device statistics THEN the system SHALL render a visual progress bar for each device proportional to its usage percentage
4. WHEN calculating usage percentages THEN the system SHALL compute the percentage as (device scans / total scans) × 100
5. WHEN ordering devices THEN the system SHALL sort them by scan count in descending order

### Requirement 2

**User Story:** As a user, I want to see source breakdown with visual representations, so that I can understand which scanning methods are being used most frequently.

#### Acceptance Criteria

1. WHEN the user views the Analytics dashboard THEN the system SHALL display a "Source Breakdown" section
2. WHEN displaying source statistics THEN the system SHALL show each source name, scan count, and usage percentage
3. WHEN displaying source statistics THEN the system SHALL render a visual progress bar for each source proportional to its usage percentage
4. WHEN multiple sources exist THEN the system SHALL use distinct color gradients for visual differentiation
5. WHEN calculating source percentages THEN the system SHALL ensure all percentages sum to approximately 100%

### Requirement 3

**User Story:** As a user, I want to see time-based analytics of scan activity, so that I can identify patterns and peak usage times.

#### Acceptance Criteria

1. WHEN the user views the Analytics dashboard THEN the system SHALL display a "Scan Activity by Hour" section
2. WHEN displaying hourly statistics THEN the system SHALL show scan counts for each hour of the day (0-23)
3. WHEN displaying hourly data THEN the system SHALL render visual bars representing scan volume for each hour
4. WHEN no scans exist for an hour THEN the system SHALL display that hour with a count of zero
5. WHEN calculating hourly statistics THEN the system SHALL parse the scan_ts or timestamp field to extract the hour

### Requirement 4

**User Story:** As a user, I want to see analytics about individual tags, so that I can understand which tags are scanned most frequently and track their usage patterns.

#### Acceptance Criteria

1. WHEN the user views the Analytics dashboard THEN the system SHALL display a "Top Tags" section
2. WHEN displaying tag statistics THEN the system SHALL show tag UID, total scan count, and first/last seen timestamps
3. WHEN displaying tag statistics THEN the system SHALL show the number of unique devices that scanned each tag
4. WHEN ordering tags THEN the system SHALL sort them by scan count in descending order
5. WHEN displaying tag data THEN the system SHALL limit the display to the top 10 most scanned tags

### Requirement 5

**User Story:** As a user, I want to see summary statistics and key insights, so that I can quickly understand the overall state of my tracking system.

#### Acceptance Criteria

1. WHEN the user views the Analytics dashboard THEN the system SHALL display a "Summary Insights" section at the top
2. WHEN displaying summary insights THEN the system SHALL show total scans, unique tags, unique devices, and date range
3. WHEN calculating date range THEN the system SHALL determine the earliest and latest scan timestamps
4. WHEN displaying insights THEN the system SHALL calculate and show the average scans per day
5. WHEN displaying insights THEN the system SHALL identify and show the most active device and most active hour

### Requirement 6

**User Story:** As a user, I want the analytics view to be visually consistent with the application's neon theme, so that the interface feels cohesive and professional.

#### Acceptance Criteria

1. WHEN rendering analytics components THEN the system SHALL use the existing CSS color variables (--primary, --secondary, --accent)
2. WHEN displaying visual bars THEN the system SHALL apply gradient backgrounds using the theme colors
3. WHEN rendering sections THEN the system SHALL use the existing card styling with glass morphism effects
4. WHEN displaying text THEN the system SHALL maintain consistent typography with the rest of the application
5. WHEN applying hover effects THEN the system SHALL use smooth transitions consistent with the existing UI

### Requirement 7

**User Story:** As a user, I want to easily navigate between the dashboard and analytics views, so that I can switch contexts without confusion.

#### Acceptance Criteria

1. WHEN the user clicks the Analytics tab THEN the system SHALL hide the dashboard view and display the analytics view
2. WHEN the user clicks the Dashboard tab from analytics THEN the system SHALL hide the analytics view and display the dashboard view
3. WHEN switching views THEN the system SHALL update the active state of navigation tabs
4. WHEN the analytics view is displayed THEN the system SHALL provide a "Back to Dashboard" button
5. WHEN navigation occurs THEN the system SHALL maintain smooth transitions without page reloads

### Requirement 8

**User Story:** As a user, I want the analytics to update with fresh data, so that I can see current statistics without manually refreshing.

#### Acceptance Criteria

1. WHEN new scan events arrive via socket THEN the system SHALL update the analytics calculations if the analytics view is active
2. WHEN the user switches to the analytics view THEN the system SHALL recalculate all statistics from the current events array
3. WHEN events are loaded from the API THEN the system SHALL ensure analytics reflect the complete dataset
4. WHEN the analytics view is not active THEN the system SHALL defer calculations until the view is displayed
5. WHEN recalculating analytics THEN the system SHALL complete the operation within 100 milliseconds for datasets up to 1000 events
