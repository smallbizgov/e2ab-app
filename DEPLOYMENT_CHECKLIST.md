# CRITICAL: Remove service-account.json from repository
# 1. Delete the file: rm Backend/credentials/service-account.json
# 2. Rotate credentials in Google Cloud Console
# 3. Set environment variables instead

# Frontend Environment Variables (Vite)
VITE_FIREBASE_API_KEY=your_api_key_here
VITE_FIREBASE_PROJECT_ID=your_project_id_here
VITE_FIREBASE_AUTH_DOMAIN=your_project_id.firebaseapp.com
VITE_FIREBASE_STORAGE_BUCKET=your_project_id.firebasestorage.app
VITE_FIREBASE_MESSAGING_SENDER_ID=your_sender_id_here
VITE_FIREBASE_APP_ID=your_app_id_here
VITE_API_BASE_URL=https://us-central1-your_project_id.cloudfunctions.net

# Environment
NODE_ENV=production