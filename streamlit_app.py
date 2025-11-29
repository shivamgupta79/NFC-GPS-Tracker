"""
NFC Tracking Application - Streamlit Dashboard
Main entry point for the Streamlit application.
"""

import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from datetime import datetime
import time

# Import local modules
import database as db
import export
import api


# Page configuration
st.set_page_config(
    page_title="NFC Tracker Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
db.init_database()

# Start Flask API in background thread (only once)
if 'api_started' not in st.session_state:
    api.start_api_thread(port=5000)
    st.session_state.api_started = True

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 1

if 'search_query' not in st.session_state:
    st.session_state.search_query = ""

if 'device_filter' not in st.session_state:
    st.session_state.device_filter = ""

if 'source_filter' not in st.session_state:
    st.session_state.source_filter = ""


def render_statistics():
    """Display key metrics."""
    col1, col2, col3, col4 = st.columns(4)
    
    unique_tags = db.get_unique_tag_count()
    total_scans = db.get_total_scan_count()
    total_locations = db.get_location_count()
    
    with col1:
        st.metric("Unique Tags", unique_tags, help="Number of unique NFC tags scanned")
    
    with col2:
        st.metric("Total Scans", total_scans, help="Total number of scan events")
    
    with col3:
        st.metric("Locations", total_locations, help="Total location updates")
    
    with col4:
        st.metric("Status", "🟢 Online", help="System status")


def render_map(scans):
    """Create and display Folium map with scan markers."""
    # Filter scans with valid coordinates
    valid_scans = [s for s in scans if s.get('lat') and s.get('lon')]
    
    if not valid_scans:
        st.info("No scan events with GPS coordinates to display on map.")
        return
    
    # Create map centered on first scan or default location
    if valid_scans:
        center_lat = valid_scans[0]['lat']
        center_lon = valid_scans[0]['lon']
    else:
        center_lat, center_lon = 0, 0
    
    m = folium.Map(location=[center_lat, center_lon], zoom_start=2)
    
    # Add markers for each scan
    for scan in valid_scans[:100]:  # Limit to 100 markers for performance
        popup_text = f"""
        <b>Tag:</b> {scan['tag_uid']}<br>
        <b>Device:</b> {scan.get('device', 'N/A')}<br>
        <b>Time:</b> {scan.get('scan_ts', scan.get('timestamp', 'N/A'))}
        """
        
        folium.Marker(
            location=[scan['lat'], scan['lon']],
            popup=folium.Popup(popup_text, max_width=300),
            tooltip=scan['tag_uid']
        ).add_to(m)
    
    # Fit bounds to show all markers
    if len(valid_scans) > 1:
        bounds = [[s['lat'], s['lon']] for s in valid_scans[:100]]
        m.fit_bounds(bounds)
    
    # Display map
    st_folium(m, width=None, height=400)


def apply_filters(scans):
    """Apply search and filter to scan events."""
    filtered = scans
    
    # Apply search query
    if st.session_state.search_query:
        query = st.session_state.search_query.lower()
        filtered = [
            s for s in filtered
            if query in str(s.get('tag_uid', '')).lower()
            or query in str(s.get('device', '')).lower()
            or query in str(s.get('source', '')).lower()
        ]
    
    # Apply device filter
    if st.session_state.device_filter:
        filtered = [s for s in filtered if s.get('device') == st.session_state.device_filter]
    
    # Apply source filter
    if st.session_state.source_filter:
        filtered = [s for s in filtered if s.get('source') == st.session_state.source_filter]
    
    return filtered


def render_data_table(scans):
    """Display paginated, searchable table of scan events."""
    # Search and filters
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        search = st.text_input("🔍 Search", value=st.session_state.search_query, 
                               placeholder="Search tag UID, device, or source...",
                               key="search_input")
        if search != st.session_state.search_query:
            st.session_state.search_query = search
            st.session_state.current_page = 1
            st.rerun()
    
    # Get unique devices and sources
    devices = db.get_unique_devices()
    sources = db.get_unique_sources()
    
    with col2:
        device_filter = st.selectbox("Device", ["All Devices"] + devices, 
                                     index=0 if not st.session_state.device_filter 
                                     else devices.index(st.session_state.device_filter) + 1 
                                     if st.session_state.device_filter in devices else 0,
                                     key="device_select")
        if device_filter != "All Devices" and device_filter != st.session_state.device_filter:
            st.session_state.device_filter = device_filter
            st.session_state.current_page = 1
            st.rerun()
        elif device_filter == "All Devices" and st.session_state.device_filter:
            st.session_state.device_filter = ""
            st.session_state.current_page = 1
            st.rerun()
    
    with col3:
        source_filter = st.selectbox("Source", ["All Sources"] + sources,
                                     index=0 if not st.session_state.source_filter
                                     else sources.index(st.session_state.source_filter) + 1
                                     if st.session_state.source_filter in sources else 0,
                                     key="source_select")
        if source_filter != "All Sources" and source_filter != st.session_state.source_filter:
            st.session_state.source_filter = source_filter
            st.session_state.current_page = 1
            st.rerun()
        elif source_filter == "All Sources" and st.session_state.source_filter:
            st.session_state.source_filter = ""
            st.session_state.current_page = 1
            st.rerun()
    
    # Apply filters
    filtered_scans = apply_filters(scans)
    
    # Pagination
    items_per_page = 50
    total_items = len(filtered_scans)
    total_pages = max(1, (total_items + items_per_page - 1) // items_per_page)
    
    # Ensure current page is valid
    if st.session_state.current_page > total_pages:
        st.session_state.current_page = total_pages
    
    start_idx = (st.session_state.current_page - 1) * items_per_page
    end_idx = start_idx + items_per_page
    page_scans = filtered_scans[start_idx:end_idx]
    
    # Display count
    st.write(f"**Showing {len(page_scans)} of {total_items} events**")
    
    # Convert to DataFrame for display
    if page_scans:
        df = pd.DataFrame(page_scans)
        
        # Format coordinates
        if 'lat' in df.columns and 'lon' in df.columns:
            df['coordinates'] = df.apply(
                lambda row: f"{row['lat']:.6f}, {row['lon']:.6f}" 
                if pd.notna(row['lat']) and pd.notna(row['lon']) else "—",
                axis=1
            )
        
        # Select and reorder columns for display
        display_cols = ['id', 'tag_uid', 'device', 'source', 'coordinates', 'scan_ts']
        display_df = df[[col for col in display_cols if col in df.columns]]
        
        st.dataframe(display_df, use_container_width=True, hide_index=True)
    else:
        st.info("No scan events found matching your filters.")
    
    # Pagination controls
    if total_pages > 1:
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col1:
            if st.button("⬅️ Previous", disabled=st.session_state.current_page == 1):
                st.session_state.current_page -= 1
                st.rerun()
        
        with col2:
            st.write(f"Page {st.session_state.current_page} of {total_pages}")
        
        with col3:
            if st.button("Next ➡️", disabled=st.session_state.current_page == total_pages):
                st.session_state.current_page += 1
                st.rerun()


def main():
    """Main application."""
    # Header
    st.title("📱 NFC Tracker Dashboard")
    st.markdown("Real-time NFC tag tracking with GPS coordinates")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Controls")
        
        # Refresh button
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
        
        # Auto-refresh toggle
        auto_refresh = st.checkbox("Auto-refresh (30s)", value=False)
        
        st.divider()
        
        # Export section
        st.subheader("📥 Export Data")
        
        # Get all scans for export
        all_scans = db.get_all_scans(limit=5000)
        
        if all_scans:
            # CSV export
            csv_data = export.generate_csv(all_scans)
            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name=f"nfc_scans_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
            
            # Excel export
            excel_data = export.generate_excel(all_scans)
            st.download_button(
                label="Download Excel",
                data=excel_data,
                file_name=f"nfc_scans_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        else:
            st.info("No data to export")
        
        st.divider()
        
        # Clear data section
        st.subheader("🗑️ Clear Data")
        if st.button("Clear All Data", type="secondary", use_container_width=True):
            if st.session_state.get('confirm_clear'):
                db.clear_all_data()
                st.session_state.confirm_clear = False
                st.success("All data cleared!")
                time.sleep(1)
                st.rerun()
            else:
                st.session_state.confirm_clear = True
                st.warning("Click again to confirm")
        
        st.divider()
        
        # API Info
        st.subheader("🔌 API Endpoints")
        st.code("POST /api/scan", language="text")
        st.code("POST /api/location", language="text")
        st.caption("API running on port 5000")
        
        # NFC Scanner link
        st.markdown("---")
        st.markdown("📱 [Open NFC Scanner](static/nfc.html)")
    
    # Main content
    # Statistics
    render_statistics()
    
    st.divider()
    
    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["📊 Data Table", "🗺️ Map View", "📍 Recent Activity"])
    
    # Get scan data
    scans = db.get_all_scans(limit=1000)
    
    with tab1:
        st.subheader("Scan Events")
        render_data_table(scans)
    
    with tab2:
        st.subheader("Scan Locations")
        render_map(scans)
    
    with tab3:
        st.subheader("Recent Scans")
        recent_scans = scans[:20]
        
        if recent_scans:
            for scan in recent_scans:
                with st.container():
                    col1, col2, col3 = st.columns([2, 2, 1])
                    
                    with col1:
                        st.write(f"**{scan['tag_uid']}**")
                        st.caption(f"Device: {scan.get('device', 'N/A')}")
                    
                    with col2:
                        coords = f"{scan['lat']:.6f}, {scan['lon']:.6f}" if scan.get('lat') and scan.get('lon') else "No GPS"
                        st.write(coords)
                        st.caption(f"Source: {scan.get('source', 'N/A')}")
                    
                    with col3:
                        timestamp = scan.get('scan_ts', scan.get('timestamp', ''))
                        if timestamp:
                            try:
                                dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                                st.write(dt.strftime("%H:%M:%S"))
                                st.caption(dt.strftime("%Y-%m-%d"))
                            except:
                                st.write(timestamp[:10])
                    
                    st.divider()
        else:
            st.info("No recent scans")
    
    # Auto-refresh
    if auto_refresh:
        time.sleep(30)
        st.rerun()


if __name__ == "__main__":
    main()
