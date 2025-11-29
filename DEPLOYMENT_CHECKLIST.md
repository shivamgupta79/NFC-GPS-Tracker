# 📋 Deployment Checklist

Use this checklist to deploy your NFC Tracker to Streamlit Cloud.

## ✅ Pre-Deployment Checklist

### Local Testing
- [ ] Installed Python dependencies: `pip install -r requirements.txt`
- [ ] Tested app locally: `streamlit run streamlit_app.py`
- [ ] Verified dashboard loads at http://localhost:8501
- [ ] Verified API responds at http://localhost:5000/health
- [ ] Tested NFC scanner at http://localhost:8501/static/nfc.html
- [ ] Tested data export (CSV and Excel)
- [ ] Tested clear data functionality

### Files Check
- [ ] `streamlit_app.py` exists
- [ ] `database.py` exists
- [ ] `api.py` exists
- [ ] `export.py` exists
- [ ] `requirements.txt` exists
- [ ] `.streamlit/config.toml` exists
- [ ] `static/nfc.html` exists
- [ ] `README.md` exists
- [ ] `.gitignore` exists

## 📤 GitHub Upload Checklist

### Git Setup
- [ ] Initialized Git: `git init`
- [ ] Added all files: `git add .`
- [ ] Created initial commit: `git commit -m "Initial commit"`
- [ ] Created GitHub repository
- [ ] Connected remote: `git remote add origin <URL>`
- [ ] Pushed to GitHub: `git push -u origin main`

### Verify on GitHub
- [ ] All files visible on GitHub
- [ ] `streamlit_app.py` is present
- [ ] `requirements.txt` is present
- [ ] No sensitive data committed (check `.gitignore`)

## ☁️ Streamlit Cloud Deployment Checklist

### Account Setup
- [ ] Created Streamlit Cloud account at share.streamlit.io
- [ ] Connected GitHub account
- [ ] Authorized Streamlit to access repository

### Deployment Configuration
- [ ] Clicked "New app" in Streamlit Cloud
- [ ] Selected correct repository
- [ ] Selected `main` branch
- [ ] Set main file path to `streamlit_app.py`
- [ ] Clicked "Deploy"

### Post-Deployment
- [ ] Waited for deployment to complete (2-5 minutes)
- [ ] Checked deployment logs for errors
- [ ] Received app URL (e.g., `https://your-app.streamlit.app`)
- [ ] Tested dashboard loads
- [ ] Tested API endpoint: `https://your-app.streamlit.app/api/health`
- [ ] Tested NFC scanner: `https://your-app.streamlit.app/static/nfc.html`

## 📱 Mobile Scanner Configuration

### Scanner Setup
- [ ] Opened NFC scanner on Android phone (Chrome)
- [ ] Updated server URL to: `https://your-app.streamlit.app/api/scan`
- [ ] Enabled location permissions
- [ ] Enabled NFC in phone settings
- [ ] Tested scanning an NFC tag
- [ ] Verified scan appears in dashboard

## 🧪 Final Testing

### Dashboard Tests
- [ ] Statistics display correctly
- [ ] Map shows scan locations
- [ ] Data table displays scans
- [ ] Search functionality works
- [ ] Device filter works
- [ ] Source filter works
- [ ] Pagination works
- [ ] CSV export works
- [ ] Excel export works
- [ ] Clear data works (with confirmation)

### API Tests
- [ ] POST /api/scan accepts data
- [ ] POST /api/location accepts data
- [ ] GET /api/events returns data
- [ ] GET /api/locations returns data
- [ ] POST /api/clear clears data
- [ ] GET /health returns OK

### Mobile Tests
- [ ] NFC scanner loads on mobile
- [ ] Can scan NFC tags
- [ ] GPS location captured
- [ ] Data appears in dashboard
- [ ] Location streaming works (if enabled)

## 🎉 Launch Checklist

### Documentation
- [ ] Updated README with live URL
- [ ] Documented any custom configuration
- [ ] Added usage instructions for team

### Sharing
- [ ] Copied app URL
- [ ] Shared with team/users
- [ ] Documented API endpoints for developers
- [ ] Created user guide (if needed)

### Monitoring
- [ ] Bookmarked Streamlit Cloud dashboard
- [ ] Set up notifications for app errors (optional)
- [ ] Documented how to check logs

## 🔄 Maintenance Checklist

### Regular Updates
- [ ] Know how to push updates: `git push origin main`
- [ ] Understand Streamlit auto-redeploys on push
- [ ] Know how to check deployment logs
- [ ] Know how to restart app if needed

### Troubleshooting
- [ ] Know where to find error logs (Streamlit Cloud dashboard)
- [ ] Have backup of database schema
- [ ] Documented common issues and solutions

## ⚠️ Important Reminders

- ✅ Database is ephemeral on Streamlit Cloud (resets on restart)
- ✅ API runs on port 5000 internally (Streamlit handles routing)
- ✅ CORS is enabled for all origins (consider restricting for production)
- ✅ Free tier has usage limits (check Streamlit Cloud docs)
- ✅ App sleeps after inactivity (wakes on first request)

## 📞 Support Resources

- Streamlit Docs: https://docs.streamlit.io
- Streamlit Community: https://discuss.streamlit.io
- GitHub Issues: Create in your repository
- This Project: See README.md and other docs

---

## ✨ Completion

Once all items are checked, your NFC Tracker is fully deployed and operational!

**Your App URL**: `https://_____________________.streamlit.app`

**Deployed on**: ___________________

**Notes**: 
_____________________________________________
_____________________________________________
_____________________________________________
