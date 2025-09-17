---
description: Repository Information Overview
alwaysApply: true
---

# EtoAudioBook Information

## Summary

EtoAudioBook is a fullstack application for text-to-speech audiobook generation. It allows users to upload manuscripts, automatically detect character roles, assign voices to characters, and generate audiobooks with distinct voices for each character.

## Structure

- **Frontend/**: React 19 + TypeScript frontend with MUI v7
- **Backend/**: Flask API with Google Cloud TTS integration
- **functions/**: Firebase Cloud Functions for text processing and audio synthesis
- **Ebook_Proj/**: Sample ebook content for testing
- **User_Stories/**: User stories and requirements documentation

## Language & Runtime

**Frontend**:

- **Language**: TypeScript/JavaScript
- **Framework**: React 19
- **Build System**: Vite 7
- **Package Manager**: npm

**Backend**:

- **Language**: Python
- **Framework**: Firebase Cloud Functions
- **Package Manager**: pip

## Dependencies

**Frontend Main Dependencies**:

- React 19.0.0
- React Router 7.0.0
- Material UI 7.0.0
- Axios 1.6.0
- Firebase 10.0.0

**Backend Main Dependencies**:

- firebase_functions ~= 0.1.0
- firebase_admin ~= 6.2.0
- google-cloud-texttospeech ~= 2.14.0
- google-cloud-firestore ~= 2.11.1
- google-cloud-storage ~= 2.10.0

## Build & Installation

**Frontend**:

```bash
cd Frontend
npm install
npm run dev    # Development server
npm run build  # Production build
```

**Backend/Functions**:

```bash
cd functions
pip install -r requirements.txt
firebase serve --only functions  # Local development
firebase deploy --only functions  # Deployment
```

## Firebase Configuration

**Hosting**: Frontend/dist directory
**Functions**: Python-based Cloud Functions
**Firestore**: Used for storing project data, character information
**Storage**: Used for storing audio files

## Main Components

**API Endpoints**:

- `/voices`: GET - Retrieves available TTS voices
- `/detect_roles`: POST - Extracts character roles from manuscript
- `/synthesize`: POST - Generates audio for characters

**Frontend Pages**:

- Home: Entry point
- Upload: Manuscript upload
- VoiceSetup: Character voice assignment
- AudioGeneration: Generate audiobook
- AudioPlayer: Play generated audiobook

## Testing

**Framework**: Vitest
**Run Command**:

```bash
cd Frontend
npm test
```

## Text Processing

The application uses a pattern-matching approach to detect character dialogue in manuscripts. It identifies dialogue patterns like:

```
**Character Name:** dialogue text
```

Character extraction is handled in the `character_extraction.py` module, which uses regex patterns to identify speakers and their dialogue.---
description: Repository Information Overview
alwaysApply: true

---

# EtoAudioBook Information

## Summary

EtoAudioBook is a fullstack application for text-to-speech audiobook generation. It allows users to upload manuscripts, automatically detect character roles, assign voices to characters, and generate audiobooks with distinct voices for each character.

## Structure

- **Frontend/**: React 19 + TypeScript frontend with MUI v7
- **Backend/**: Flask API with Google Cloud TTS integration
- **functions/**: Firebase Cloud Functions for text processing and audio synthesis
- **Ebook_Proj/**: Sample ebook content for testing
- **User_Stories/**: User stories and requirements documentation

## Language & Runtime

**Frontend**:

- **Language**: TypeScript/JavaScript
- **Framework**: React 19
- **Build System**: Vite 7
- **Package Manager**: npm

**Backend**:

- **Language**: Python
- **Framework**: Firebase Cloud Functions
- **Package Manager**: pip

## Dependencies

**Frontend Main Dependencies**:

- React 19.0.0
- React Router 7.0.0
- Material UI 7.0.0
- Axios 1.6.0
- Firebase 10.0.0

**Backend Main Dependencies**:

- firebase_functions ~= 0.1.0
- firebase_admin ~= 6.2.0
- google-cloud-texttospeech ~= 2.14.0
- google-cloud-firestore ~= 2.11.1
- google-cloud-storage ~= 2.10.0

## Build & Installation

**Frontend**:

```bash
cd Frontend
npm install
npm run dev    # Development server
npm run build  # Production build
```

**Backend/Functions**:

```bash
cd functions
pip install -r requirements.txt
firebase serve --only functions  # Local development
firebase deploy --only functions  # Deployment
```

## Firebase Configuration

**Hosting**: Frontend/dist directory
**Functions**: Python-based Cloud Functions
**Firestore**: Used for storing project data, character information
**Storage**: Used for storing audio files

## Main Components

**API Endpoints**:

- `/voices`: GET - Retrieves available TTS voices
- `/detect_roles`: POST - Extracts character roles from manuscript
- `/synthesize`: POST - Generates audio for characters

**Frontend Pages**:

- Home: Entry point
- Upload: Manuscript upload
- VoiceSetup: Character voice assignment
- AudioGeneration: Generate audiobook
- AudioPlayer: Play generated audiobook

## Testing

**Framework**: Vitest
**Run Command**:

```bash
cd Frontend
npm test
```

## Text Processing

The application uses a pattern-matching approach to detect character dialogue in manuscripts. It identifies dialogue patterns like:

```
**Character Name:** dialogue text
```

Character extraction is handled in the `character_extraction.py` module, which uses regex patterns to identify speakers and their dialogue.
