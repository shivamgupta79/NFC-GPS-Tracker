# Implementation Plan

- [ ] 1. Create analytics calculation functions
  - Create a new section in the existing JavaScript code for analytics calculations
  - Implement pure functions that process the events array
  - _Requirements: 1.4, 2.5, 3.5, 5.3, 5.4, 5.5_

- [ ] 1.1 Implement calculateDeviceStats function
  - Accept events array as parameter
  - Group events by device and count occurrences
  - Calculate percentage for each device
  - Sort by count descending
  - Return array of {device, count, percentage} objects
  - _Requirements: 1.2, 1.4, 1.5_

- [ ] 1.2 Implement calculateSourceStats function
  - Accept events array as parameter
  - Group events by source and count occurrences
  - Calculate percentage for each source
  - Ensure percentages sum to ~100%
  - Return array of {source, count, percentage} objects
  - _Requirements: 2.2, 2.5_

- [ ] 1.3 Implement calculateHourlyStats function
  - Accept events array as parameter
  - Initialize array with all 24 hours (0-23) set to count 0
  - Parse scan_ts or timestamp to extract hour
  - Increment count for each hour
  - Return array of {hour, count} objects
  - _Requirements: 3.2, 3.4, 3.5_

- [ ] 1.4 Implement calculateTagStats function
  - Accept events array as parameter
  - Group events by tag_uid
  - For each tag, count total scans, unique devices, first/last seen
  - Sort by count descending
  - Limit to top 10 tags
  - Return array of {tagUid, count, uniqueDevices, firstSeen, lastSeen} objects
  - _Requirements: 4.2, 4.3, 4.4, 4.5_

- [ ] 1.5 Implement calculateSummaryInsights function
  - Accept events array as parameter
  - Calculate total scans, unique tags, unique devices
  - Determine earliest and latest timestamps for date range
  - Calculate average scans per day
  - Identify most active device and most active hour
  - Return insights object with all metrics
  - _Requirements: 5.2, 5.3, 5.4, 5.5_

- [ ] 2. Create analytics rendering functions
  - Implement functions that generate HTML strings with inline styles
  - Use existing CSS variables for theming
  - Ensure all visual bars are proportional to data values
  - _Requirements: 1.3, 2.3, 3.3, 6.1, 6.2, 6.3_

- [ ] 2.1 Implement renderProgressBar helper function
  - Accept percentage and gradient colors as parameters
  - Generate HTML for a progress bar with proper width
  - Apply gradient background using CSS variables
  - Return HTML string
  - _Requirements: 1.3, 2.3, 6.2_

- [ ] 2.2 Implement renderSummaryInsights function
  - Accept insights object as parameter
  - Generate HTML for summary cards showing key metrics
  - Format dates and numbers appropriately
  - Use existing card styling with glass morphism
  - Return HTML string
  - _Requirements: 5.1, 5.2, 6.3_

- [ ] 2.3 Implement renderDeviceAnalytics function
  - Accept deviceStats array as parameter
  - Generate HTML section with "Top Devices" heading
  - For each device, render name, count, percentage, and progress bar
  - Use theme colors for visual bars
  - Return HTML string
  - _Requirements: 1.1, 1.2, 1.3, 6.1_

- [ ] 2.4 Implement renderSourceAnalytics function
  - Accept sourceStats array as parameter
  - Generate HTML section with "Source Breakdown" heading
  - For each source, render name, count, percentage, and progress bar
  - Use distinct gradient colors for differentiation
  - Return HTML string
  - _Requirements: 2.1, 2.2, 2.3, 2.4_

- [ ] 2.5 Implement renderHourlyAnalytics function
  - Accept hourlyStats array as parameter
  - Generate HTML section with "Scan Activity by Hour" heading
  - For each hour, render hour label, count, and visual bar
  - Scale bars relative to maximum hour count
  - Return HTML string
  - _Requirements: 3.1, 3.2, 3.3_

- [ ] 2.6 Implement renderTagAnalytics function
  - Accept tagStats array as parameter
  - Generate HTML section with "Top Tags" heading
  - For each tag, render UID, count, unique devices, first/last seen
  - Format timestamps for readability
  - Return HTML string
  - _Requirements: 4.1, 4.2, 4.3_

- [ ] 3. Implement enhanced showAnalytics function
  - Replace the existing basic showAnalytics function
  - Call all calculation functions to process events data
  - Call all rendering functions to generate HTML
  - Combine all sections into complete analytics view
  - Handle empty dataset gracefully
  - _Requirements: 1.1, 2.1, 3.1, 4.1, 5.1, 8.2_

- [ ] 3.1 Add empty dataset handling
  - Check if events array is empty
  - Display friendly message when no data available
  - Provide link back to dashboard
  - _Requirements: Error Handling_

- [ ] 3.2 Integrate all analytics sections
  - Combine summary, devices, sources, hourly, and tags sections
  - Apply consistent spacing and layout
  - Add "Back to Dashboard" button at bottom
  - Inject complete HTML into DOM
  - _Requirements: 7.4_

- [ ] 4. Update view navigation logic
  - Enhance existing navigation tab click handlers
  - Ensure proper view switching between dashboard and analytics
  - Update active tab styling
  - _Requirements: 7.1, 7.2, 7.3, 7.5_

- [ ] 4.1 Update analytics tab click handler
  - Hide dashboard view (set display: none)
  - Call showAnalytics() to render analytics view
  - Update active class on navigation tabs
  - _Requirements: 7.1, 7.3_

- [ ] 4.2 Update dashboard tab click handler
  - Remove analytics view from DOM if present
  - Show dashboard view (set display: grid)
  - Update active class on navigation tabs
  - _Requirements: 7.2, 7.3_

- [ ] 4.3 Add back button handler in analytics view
  - Attach click handler to "Back to Dashboard" button
  - Trigger dashboard tab click to return to main view
  - _Requirements: 7.4_

- [ ] 5. Add analytics update mechanism
  - Implement logic to refresh analytics when data changes
  - Optimize to avoid unnecessary recalculations
  - _Requirements: 8.1, 8.2, 8.3_

- [ ] 5.1 Add analytics refresh on socket events
  - Check if analytics view is currently active
  - If active, recalculate and re-render analytics
  - If not active, defer until view is shown
  - _Requirements: 8.1_

- [ ] 5.2 Ensure analytics use current events array
  - Verify calculations use the global events array
  - Ensure no stale data is displayed
  - _Requirements: 8.3_

- [ ] 6. Add error handling and edge cases
  - Implement graceful handling of invalid data
  - Add fallbacks for missing fields
  - Prevent division by zero errors
  - _Requirements: Error Handling_

- [ ] 6.1 Add null/undefined field handling
  - Check for missing device, source, tag_uid fields
  - Use default values or skip invalid events
  - Log warnings for malformed data
  - _Requirements: Error Handling_

- [ ] 6.2 Add timestamp validation
  - Validate timestamp format before parsing
  - Skip events with invalid timestamps for time-based calculations
  - Log warnings for invalid timestamps
  - _Requirements: Error Handling_

- [ ] 6.3 Add division by zero protection
  - Check for zero total scans before calculating percentages
  - Return 0% instead of NaN or undefined
  - _Requirements: Error Handling_

- [ ] 7. Style and theme integration
  - Ensure all analytics components use existing CSS variables
  - Apply consistent styling with rest of application
  - Add hover effects and transitions
  - _Requirements: 6.1, 6.2, 6.3_

- [ ] 7.1 Apply theme colors to analytics sections
  - Use --primary, --secondary, --accent variables
  - Apply gradient backgrounds to progress bars
  - Use glass morphism effects for cards
  - _Requirements: 6.1, 6.2, 6.3_

- [ ] 7.2 Add responsive design for analytics view
  - Ensure analytics view works on mobile devices
  - Use flexible layouts that adapt to screen size
  - Test on various viewport widths
  - _Requirements: 6.3_

- [ ] 8. Testing and validation
  - Test with various dataset sizes
  - Verify calculations are accurate
  - Test view switching and navigation
  - _Requirements: All_

- [ ] 8.1 Test with empty dataset
  - Verify empty state message displays correctly
  - Ensure no errors occur with zero events
  - _Requirements: Error Handling_

- [ ] 8.2 Test with single event
  - Verify percentages calculate to 100%
  - Ensure all sections render correctly
  - _Requirements: 1.4, 2.5_

- [ ] 8.3 Test with large dataset
  - Load 500+ events and verify performance
  - Ensure calculations complete quickly
  - Verify UI remains responsive
  - _Requirements: 8.5_

- [ ] 8.4 Test view navigation
  - Click between dashboard and analytics tabs
  - Verify views switch correctly
  - Ensure no memory leaks from repeated switching
  - _Requirements: 7.1, 7.2, 7.3_

- [ ] 8.5 Test data updates
  - Simulate new scan events arriving
  - Verify analytics update when view is active
  - Verify analytics refresh when switching to view
  - _Requirements: 8.1, 8.2_

- [ ] 9. Final integration and polish
  - Review all code for consistency
  - Add code comments for complex logic
  - Verify all requirements are met
  - _Requirements: All_

- [ ] 9.1 Add code documentation
  - Document each calculation function with JSDoc comments
  - Explain complex algorithms
  - Add inline comments for clarity
  - _Requirements: Maintainability_

- [ ] 9.2 Final visual polish
  - Adjust spacing and alignment
  - Ensure smooth animations
  - Verify color contrast for accessibility
  - _Requirements: 6.1, 6.2, 6.3_

- [ ] 9.3 Cross-browser testing
  - Test on Chrome, Firefox, Safari, Edge
  - Verify all features work consistently
  - Fix any browser-specific issues
  - _Requirements: Browser Compatibility_
