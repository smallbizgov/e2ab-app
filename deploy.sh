#!/bin/bash

# Production Deployment Script for EtoAudioBook-App

set -e

echo "🚀 Starting production deployment..."

# Check if required environment variables are set
if [ -z "$FIREBASE_PROJECT_ID" ]; then
    echo "❌ Error: FIREBASE_PROJECT_ID environment variable is not set"
    exit 1
fi

# Build Frontend
echo "📦 Building Frontend..."
cd Frontend
npm ci --production
npm run build
cd ..

# Deploy Firebase Functions
echo "🔧 Deploying Firebase Functions..."
cd functions
pip install -r requirements.txt
cd ..

# Deploy to Firebase
echo "🚀 Deploying to Firebase..."
firebase deploy --project $FIREBASE_PROJECT_ID

echo "✅ Deployment completed successfully!"
echo "🌐 Your app is live at: https://$FIREBASE_PROJECT_ID.web.app"