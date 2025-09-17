# AGENTS.md

## Build/Lint/Test Commands

- **Frontend**: `cd Frontend && npm run dev` (Vite) or `npm start` (CRA), `npm run build`, `npm test`
- **Backend**: `cd Backend && python app.py` (dev), `pip install -r requirements.txt`
- **Single test**: `cd Frontend && npm test -- --testNamePattern="TestName"`
- **Make commands**: `make run-all`, `make test`, `make format`, `make lint`, `make setup`
- **Backend test with coverage**: `cd Backend && pytest tests/ -v --cov=. --cov-report=term-missing`

## Architecture & Structure

- **Fullstack app**: React 19 + TypeScript frontend + Flask backend for text-to-speech audiobook generation
- **Backend** (`Backend/`): Flask API with Google Cloud TTS integration, handles role detection & speech synthesis
- **Frontend** (`Frontend/`): React 19 + TypeScript + MUI v7 + React Router v7 with CSS Modules
- **Key APIs**: `/api/detect-roles` (POST), `/api/voices` (GET), `/api/synthesize` (POST)
- **Database**: None (stateless API)
- **Text Format**: Markdown pattern `**Character Name:** dialogue` for role detection

## Code Style Guidelines

- **Python**: Snake_case functions/variables, PascalCase classes, Black formatter (88 chars), type hints required
- **TypeScript/React**: PascalCase components, camelCase functions/variables, functional components with hooks, strict TypeScript
- **MUI Integration**: Use sx prop for inline styles, CSS Modules for component-specific styles, MUI theme system
- **Imports**: Grouped (external, MUI, internal, relative), React imports first, TypeScript interfaces
- **Error handling**: Try/catch with JSON error responses, MUI Alert components, TypeScript error types
- **Files**: `.env` for secrets (use `get_credentials()` from `credentials.py`), never commit credentials
- **Security**: Environment variables only, validate all inputs, use Google Cloud service accounts
