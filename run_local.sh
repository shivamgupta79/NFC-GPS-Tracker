#!/bin/bash
echo "Starting NFC Tracker Streamlit App..."
echo ""
echo "Dashboard will be available at: http://localhost:8501"
echo "API will be available at: http://localhost:5000"
echo "NFC Scanner: http://localhost:8501/static/nfc.html"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
streamlit run streamlit_app.py
