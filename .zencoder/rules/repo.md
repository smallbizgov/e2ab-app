@https_fn.on_request()
def projects(req: https_fn.Request) -> https_fn.Response:
"""Get all projects from Firestore."""

    # Handle preflight OPTIONS request
    if req.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response('', status=204, headers=headers)

    try:
        db = firestore.client()
        projects_ref = db.collection('projects').stream()
        projects_list = [doc.to_dict() for doc in projects_ref]
        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, OPTIONS',@https_fn.on_request()

def projects(req: https_fn.Request) -> https_fn.Response:
"""Get all projects from Firestore."""

    # Handle preflight OPTIONS request
    if req.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response('', status=204, headers=headers)

    try:
        db = firestore.client()
        projects_ref = db.collection('projects').stream()
        projects_list = [doc.to_dict() for doc in projects_ref]
        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response(
            json.dumps(projects_list),
            status=200,
            headers=headers
        )
    except Exception as e:
        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        }
        return https_fn.Response(
            json.dumps({'error': str(e)}),
            status=500,
            headers=headers
        )

            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response(
            json.dumps(projects_list),
            status=200,
            headers=headers
        )
    except Exception as e:
        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        }
        return https_fn.Response(
            json.dumps({'error': str(e)}),
            status=500,
            headers=headers
        )

---

description: Repository Information Overview
alwaysApply: true

---

# EtoAudioBook-App Repository Information

## Repository Summary

EtoAudioBook-App is a web application for converting e-books to audiobooks. It uses Firebase for backend services and React for the frontend. The application allows users to upload manuscripts, detect character roles, assign voices to characters, and generate audio files.

## Repository Structure

- **Backend**: Flask-based Python backend API
- **Frontend**: React/TypeScript frontend with Material UI
- **Frontend-Vite**: Alternative frontend implementation
- **functions**: Firebase Cloud Functions for serverless operations
- **docs**: Documentation and project resources
- **scripts**: Utility scripts for the project

## Projects

### Firebase Functions

**Configuration File**: functions/main.py

#### Language & Runtime

**Language**: Python
**Version**: Python 3.12 (based on **pycache** files)
**Package Manager**: pip

#### Dependencies

**Main Dependencies**:

- firebase_functions~=0.1.0
- firebase_admin~=6.2.0
- google-cloud-texttospeech~=2.14.0
- google-cloud-firestore~=2.11.1
- google-cloud-storage~=2.10.0

#### Build & Installation

```bash
cd functions
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### Main Functionality

- **voices**: HTTP endpoint to get available Text-to-Speech voices with filtering
- **projects**: HTTP endpoint to get all projects from Firestore
- **detect_roles**: HTTP endpoint to extract character roles from uploaded manuscripts

### Frontend (React)

**Configuration File**: Frontend/package.json

#### Language & Runtime

**Language**: TypeScript
**Version**: TypeScript 5.2+
**Build System**: Vite 7.1.5
**Package Manager**: npm

#### Dependencies

**Main Dependencies**:

- react: ^19.0.0
- react-dom: ^19.0.0
- react-router-dom: ^7.9.1
- @mui/material: ^7.0.0
- firebase: ^10.0.0
- axios: ^1.6.0
- framer-motion: ^12.23.13

**Development Dependencies**:

- typescript: ^5.2.0
- vite: ^7.1.5
- vitest: ^3.2.4
- eslint: ^8.57.0

#### Build & Installation

```bash
cd Frontend
npm install
npm run dev    # Development server
npm run build  # Production build
```

#### Testing

**Framework**: Vitest
**Run Command**:

```bash
npm test
```

### Backend (Flask)

**Configuration File**: Backend/app.py

#### Language & Runtime

**Language**: Python
**Framework**: Flask
**Package Manager**: pip

#### Dependencies

**Main Dependencies**:

- flask
- flask_cors
- python-dotenv

#### Build & Installation

```bash
cd Backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt  # Assumed
python app.py
```

#### Main Functionality

- RESTful API with versioning (/api/v1)
- Services for audio, authentication, characters, exports, manuscripts, projects, and voices
- Models for various data entities (audio_file, character, export_job, manuscript, project, voice_assignment)

## Deployment

The application is deployed using Firebase:

- **Hosting**: Frontend/dist directory
- **Functions**: Firebase Cloud Functions from the functions directory
- **Firestore**: Database with custom security rules
- **Storage**: File storage with custom security rules
