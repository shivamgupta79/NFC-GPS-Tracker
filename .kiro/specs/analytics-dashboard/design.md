# Design Document: Analytics Dashboard Enhancement

## Overview

This design document outlines the architecture and implementation approach for enhancing the Analytics View in the NFC/GPS Tracker application. The enhancement will transform the basic analytics display into a comprehensive dashboard with visual progress bars, detailed statistics, and data-driven insights. The implementation will leverage the existing event data structure and maintain consistency with the application's vibrant neon theme.

## Architecture

The analytics dashboard will be implemented as a client-side feature within the existing single-page application. The architecture follows these principles:

1. **Data Processing Layer**: JavaScript functions that process the raw events array to compute statistics
2. **Rendering Layer**: Functions that generate HTML markup with embedded styles for visual components
3. **View Management Layer**: Navigation logic that switches between dashboard and analytics views
4. **Update Mechanism**: Event listeners that trigger analytics recalculation when data changes

### Component Structure

```
Analytics Dashboard
├── Summary Insights Section
│   ├── Total Scans
│   ├── Unique Tags
│   ├── Unique Devices
│   ├── Date Range
│   ├── Average Scans/Day
│   └── Most Active Device/Hour
├── Top Devices Section
│   └── Device List (name, count, percentage, visual bar)
├── Source Breakdown Section
│   └── Source List (name, count, percentage, visual bar)
├── Scan Activity by Hour Section
│   └── Hourly Chart (hour, count, visual bar)
└── Top Tags Section
    └── Tag List (UID, count, devices, first/last seen)
```

## Components and Interfaces

### 1. Analytics Calculator Module

**Purpose**: Process raw scan events and compute statistical data

**Functions**:

- `calculateDeviceStats(events)`: Returns array of {device, count, percentage}
- `calculateSourceStats(events)`: Returns array of {source, count, percentage}
- `calculateHourlyStats(events)`: Returns array of {hour, count}
- `calculateTagStats(events)`: Returns array of {tagUid, count, devices, firstSeen, lastSeen}
- `calculateSummaryInsights(events)`: Returns object with summary metrics

**Input**: Array of scan event objects from the global `events` variable

**Output**: Structured data objects ready for rendering

### 2. Analytics Renderer Module

**Purpose**: Generate HTML markup for analytics visualizations

**Functions**:

- `renderSummaryInsights(insights)`: Returns HTML string for summary section
- `renderDeviceAnalytics(deviceStats)`: Returns HTML string with visual bars
- `renderSourceAnalytics(sourceStats)`: Returns HTML string with visual bars
- `renderHourlyAnalytics(hourlyStats)`: Returns HTML string with time-based chart
- `renderTagAnalytics(tagStats)`: Returns HTML string for tag statistics
- `renderProgressBar(percentage, gradient)`: Returns HTML for a single progress bar

**Input**: Processed statistics objects

**Output**: HTML strings with inline styles

### 3. View Manager

**Purpose**: Handle navigation between dashboard and analytics views

**Functions**:

- `showAnalytics()`: Hide dashboard, calculate stats, render analytics view
- `hideAnalytics()`: Remove analytics view, show dashboard
- `updateActiveTab(tabName)`: Update navigation tab styling

**State Management**: Tracks current view and ensures only one view is visible

## Data Models

### Scan Event (existing)

```javascript
{
  id: number,
  tag_uid: string,
  device: string,
  source: string,
  lat: number | null,
  lon: number | null,
  timestamp: string (ISO 8601),
  scan_ts: string (ISO 8601)
}
```

### Device Statistics

```javascript
{
  device: string,
  count: number,
  percentage: number  // 0-100
}
```

### Source Statistics

```javascript
{
  source: string,
  count: number,
  percentage: number  // 0-100
}
```

### Hourly Statistics

```javascript
{
  hour: number,  // 0-23
  count: number
}
```

### Tag Statistics

```javascript
{
  tagUid: string,
  count: number,
  uniqueDevices: number,
  firstSeen: string (ISO 8601),
  lastSeen: string (ISO 8601)
}
```

### Summary Insights

```javascript
{
  totalScans: number,
  uniqueTags: number,
  uniqueDevices: number,
  dateRange: { earliest: string, latest: string },
  avgScansPerDay: number,
  mostActiveDevice: string,
  mostActiveHour: number
}
```

## Correctn
ess Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

Based on the requirements analysis, the following correctness properties must hold for the analytics dashboard implementation:

### Property 1: Device statistics completeness
*For any* device statistics output, each device entry should contain the device name, scan count, and usage percentage fields
**Validates: Requirements 1.2**

### Property 2: Device visual bar proportionality
*For any* device with a calculated usage percentage, the rendered progress bar width should equal that percentage value
**Validates: Requirements 1.3**

### Property 3: Device percentage calculation accuracy
*For any* set of scan events grouped by device, the calculated percentage for each device should equal (device scan count / total scans) × 100
**Validates: Requirements 1.4**

### Property 4: Device sorting order
*For any* list of device statistics, the devices should be ordered by scan count in descending order (highest to lowest)
**Validates: Requirements 1.5**

### Property 5: Source statistics completeness
*For any* source statistics output, each source entry should contain the source name, scan count, and usage percentage fields
**Validates: Requirements 2.2**

### Property 6: Source visual bar proportionality
*For any* source with a calculated usage percentage, the rendered progress bar width should equal that percentage value
**Validates: Requirements 2.3**

### Property 7: Source percentage sum invariant
*For any* set of source statistics, the sum of all source percentages should equal 100% within a tolerance of ±0.5%
**Validates: Requirements 2.5**

### Property 8: Hourly coverage completeness
*For any* hourly statistics output, the result should contain entries for all 24 hours (0-23), even if some have zero scans
**Validates: Requirements 3.2**

### Property 9: Hourly visual bar rendering
*For any* hour with scan data, the rendered output should include a visual bar element with width proportional to the scan count
**Validates: Requirements 3.3**

### Property 10: Hour extraction accuracy
*For any* scan event with a valid timestamp, extracting the hour should return a value between 0 and 23 that matches the hour component of the timestamp
**Validates: Requirements 3.5**

### Property 11: Tag statistics completeness
*For any* tag statistics output, each tag entry should contain the tag UID, total scan count, unique device count, and first/last seen timestamps
**Validates: Requirements 4.2, 4.3**

### Property 12: Tag sorting order
*For any* list of tag statistics, the tags should be ordered by scan count in descending order (highest to lowest)
**Validates: Requirements 4.4**

### Property 13: Tag display limit
*For any* tag statistics calculation with more than 10 tags, the output should contain exactly 10 tags (the top 10 by scan count)
**Validates: Requirements 4.5**

### Property 14: Summary insights completeness
*For any* summary insights output, it should contain total scans, unique tags count, unique devices count, date range, average scans per day, most active device, and most active hour
**Validates: Requirements 5.2**

### Property 15: Date range accuracy
*For any* set of scan events, the calculated date range should identify the earliest and latest timestamps correctly
**Validates: Requirements 5.3**

### Property 16: Average scans per day calculation
*For any* set of scan events spanning multiple days, the average scans per day should equal total scans divided by the number of days in the date range
**Validates: Requirements 5.4**

### Property 17: Most active identification
*For any* set of scan events, the identified most active device should be the device with the highest scan count, and the most active hour should be the hour with the highest scan count
**Validates: Requirements 5.5**

### Property 18: Analytics data consistency
*For any* events array, the analytics calculations should reflect all events in the array without omission or duplication
**Validates: Requirements 8.3**

## Error Handling

The analytics dashboard should handle the following error conditions gracefully:

1. **Empty Dataset**: When no scan events exist, display a message indicating no data is available rather than showing empty sections or errors
2. **Invalid Timestamps**: When scan events have malformed or missing timestamps, skip those events for time-based calculations and log a warning
3. **Missing Fields**: When scan events lack required fields (device, source, tag_uid), handle them gracefully by using default values or excluding them from relevant calculations
4. **Division by Zero**: When calculating percentages with zero total scans, return 0% rather than NaN or undefined
5. **Rendering Failures**: If HTML generation fails for any section, display an error message for that section while allowing other sections to render
6. **View Switching Errors**: If the analytics view fails to render, provide a fallback message and allow the user to return to the dashboard

## Testing Strategy

The analytics dashboard will be tested using a dual approach:

### Unit Testing

Unit tests will verify specific examples and edge cases:

- Empty dataset handling (no events)
- Single event dataset
- Events with missing or null fields
- Events with identical timestamps
- Percentage calculation with various scan distributions
- Sorting with tied values
- Date range calculation across year boundaries
- Hour extraction for edge cases (midnight, noon)

### Property-Based Testing

Property-based tests will verify universal properties across randomly generated inputs using a JavaScript property testing library (fast-check):

- Each property-based test will run a minimum of 100 iterations with randomly generated data
- Tests will generate random arrays of scan events with varying sizes (0-1000 events)
- Tests will generate random timestamps, device names, source names, and tag UIDs
- Each property test will be tagged with a comment referencing the specific correctness property from this design document using the format: `**Feature: analytics-dashboard, Property {number}: {property_text}**`

**Property Testing Library**: fast-check (JavaScript/Node.js property-based testing library)

**Test Organization**:
- Unit tests: `tests/analytics.test.js`
- Property-based tests: `tests/analytics.properties.test.js`

**Coverage Goals**:
- All calculation functions should have both unit tests and property tests
- All rendering functions should have unit tests for structure validation
- All 18 correctness properties should have corresponding property-based tests

## Implementation Notes

### Performance Considerations

- Analytics calculations should be memoized when the events array hasn't changed
- For large datasets (>1000 events), consider implementing pagination or limiting the analysis to recent events
- Visual bar rendering should use CSS transforms for smooth animations
- Avoid DOM manipulation during calculation phase; build complete HTML strings first

### Browser Compatibility

- Use standard JavaScript features compatible with modern browsers (ES6+)
- Avoid browser-specific APIs
- Test on Chrome, Firefox, Safari, and Edge

### Accessibility

- Ensure visual bars have text labels for screen readers
- Use semantic HTML elements
- Provide keyboard navigation for interactive elements
- Maintain sufficient color contrast ratios

### Maintainability

- Keep calculation logic separate from rendering logic
- Use consistent naming conventions
- Document complex calculations with inline comments
- Follow the existing code style in the application
