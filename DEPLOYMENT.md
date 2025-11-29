# Deployment Guide for Streamlit Cloud

## Prerequisites

1. GitHub account
2. Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))

## Step 1: Prepare Your Repository

1. **Initialize Git repository** (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit - NFC Tracker Streamlit App"
   ```

2. **Create a GitHub repository**:
   - Go to [github.com](https://github.com)
   - Click "New repository"
   - Name it (e.g., `nfc-tracker-streamlit`)
   - Don't initialize with README (you already have one)
   - Click "Create repository"

3. **Push to GitHub**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/nfc-tracker-streamlit.git
   git branch -M main
   git push -u origin main
   ```

## Step 2: Deploy to Streamlit Cloud

1. **Go to Streamlit Cloud**:
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

2. **Create New App**:
   - Click "New app"
   - Select your repository: `YOUR_USERNAME/nfc-tracker-streamlit`
   - Branch: `main`
   - Main file path: `streamlit_app.py`
   - Click "Deploy!"

3. **Wait for Deployment**:
   - Streamlit Cloud will install dependencies from `requirements.txt`
   - This usually takes 2-5 minutes
   - You'll see logs in real-time

4. **Your App is Live!**:
   - Once deployed, you'll get a URL like: `https://your-app-name.streamlit.app`
   - Share this URL with anyone who needs access

## Step 3: Configure API Access

The Flask API runs on port 5000 alongside Streamlit. To use the NFC scanner:

1. **Access the NFC Scanner**:
   - Your app URL + `/static/nfc.html`
   - Example: `https://your-app-name.streamlit.app/static/nfc.html`

2. **Configure Scanner**:
   - Open the NFC scanner on your mobile device
   - Update the server URL to point to your Streamlit app
   - Format: `https://your-app-name.streamlit.app/api/scan`

## Important Notes

### Database Persistence

⚠️ **Streamlit Cloud uses ephemeral storage** - the SQLite database will reset when:
- The app restarts
- You push new code
- The app is idle for too long

**Solutions**:
1. **For Production**: Use a persistent database like:
   - PostgreSQL (via Supabase, Heroku, etc.)
   - MongoDB Atlas
   - Firebase

2. **For Testing**: The current SQLite setup works fine, just be aware data is temporary

### API Port Configuration

The Flask API runs on port 5000 internally. Streamlit Cloud handles the routing automatically, so external requests to `/api/*` will work correctly.

### CORS Configuration

CORS is enabled for all origins in `api.py`. For production, you may want to restrict this to specific domains.

## Updating Your App

To update your deployed app:

```bash
git add .
git commit -m "Your update message"
git push origin main
```

Streamlit Cloud will automatically detect the changes and redeploy.

## Troubleshooting

### App Won't Start
- Check the logs in Streamlit Cloud dashboard
- Verify all files are committed to Git
- Ensure `requirements.txt` has all dependencies

### API Not Working
- Check that Flask thread is starting (look for logs)
- Verify CORS is enabled
- Test API endpoints directly: `https://your-app.streamlit.app/api/health`

### Database Errors
- Ensure `data/` directory is created (handled by `init_database()`)
- Check file permissions

## Local Testing

Before deploying, test locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py
```

The app will be available at `http://localhost:8501`
The API will be available at `http://localhost:5000`

## Custom Domain (Optional)

Streamlit Cloud allows custom domains on paid plans. See [Streamlit docs](https://docs.streamlit.io/streamlit-community-cloud/get-started/deploy-an-app/custom-domains) for details.
