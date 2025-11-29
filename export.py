"""
Export module for generating CSV and Excel files from scan data.
"""

import pandas as pd
from io import BytesIO
from typing import List, Dict


def generate_csv(scans: List[Dict]) -> bytes:
    """
    Generate CSV file from scan data.
    Returns bytes that can be used with st.download_button.
    """
    if not scans:
        # Return empty CSV with headers
        df = pd.DataFrame(columns=['id', 'tag_uid', 'device', 'source', 'lat', 'lon', 'timestamp', 'scan_ts'])
    else:
        df = pd.DataFrame(scans)
        
        # Ensure all required columns exist
        required_columns = ['id', 'tag_uid', 'device', 'source', 'lat', 'lon', 'timestamp', 'scan_ts']
        for col in required_columns:
            if col not in df.columns:
                df[col] = None
        
        # Reorder columns
        df = df[required_columns]
    
    # Convert to CSV
    csv_string = df.to_csv(index=False)
    return csv_string.encode('utf-8')


def generate_excel(scans: List[Dict]) -> bytes:
    """
    Generate Excel file from scan data.
    Returns bytes that can be used with st.download_button.
    """
    if not scans:
        # Return empty Excel with headers
        df = pd.DataFrame(columns=['id', 'tag_uid', 'device', 'source', 'lat', 'lon', 'timestamp', 'scan_ts'])
    else:
        df = pd.DataFrame(scans)
        
        # Ensure all required columns exist
        required_columns = ['id', 'tag_uid', 'device', 'source', 'lat', 'lon', 'timestamp', 'scan_ts']
        for col in required_columns:
            if col not in df.columns:
                df[col] = None
        
        # Reorder columns
        df = df[required_columns]
    
    # Convert to Excel
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Scans', index=False)
    
    output.seek(0)
    return output.getvalue()
