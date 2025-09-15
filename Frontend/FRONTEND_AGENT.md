# Frontend Development Agent Guide - EtoAudioBook

## Project Overview
EtoAudioBook is a React-based web application for converting text manuscripts into multi-voice audiobooks using AI-generated speech synthesis.

## Frontend Architecture

### Technology Stack
- **Framework**: React 19 with TypeScript
- **Router**: React Router v7 (declarative mode)
- **Component Library**: Material-UI (MUI) v7
- **Styling**: CSS Modules
- **State Management**: React Context API + useReducer
- **HTTP Client**: Axios for API communication
- **Audio**: HTML5 Audio API with MUI components
- **Build Tool**: Vite (recommended) or Create React App

### Project Structure
```
Frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/           # Reusable UI components
│   │   ├── common/          # Generic MUI-based components
│   │   ├── FileUpload/      # File upload with MUI
│   │   ├── VoiceAssignment/ # Voice selection interface
│   │   └── AudioPlayer/     # MUI-enhanced audio player
│   ├── pages/               # Page components
│   │   ├── Home/
│   │   ├── Upload/
│   │   ├── VoiceSetup/
│   │   └── AudioGeneration/
│   ├── hooks/               # Custom React hooks
│   ├── services/            # API service layer
│   ├── context/             # React Context providers
│   ├── utils/               # Helper functions
│   ├── styles/              # CSS Modules
│   ├── types/               # TypeScript type definitions
│   ├── App.tsx
│   └── index.tsx
├── package.json
└── .eslintrc.js
```

## Core Components Specification

### 1. FileUpload Component
**Purpose**: Handle manuscript file upload (.md, .txt)
**Props**: `onFileSelect: (file: File) => void`, `acceptedFormats: string[]`, `maxSize: number`
**State**: `dragActive: boolean`, `uploadProgress: number`, `error: string | null`
**MUI Components**: `Box`, `Button`, `Typography`, `LinearProgress`, `Alert`

### 2. VoiceAssignment Component
**Purpose**: Assign voices to detected characters
**Props**: `characters: Character[]`, `availableVoices: Voice[]`, `onVoiceAssign: (characterId: string, voiceId: string) => void`
**Features**: Voice preview, character list, assignment validation
**MUI Components**: `Card`, `Select`, `MenuItem`, `IconButton`, `Chip`

### 3. AudioPlayer Component
**Purpose**: Play generated audiobook with navigation
**Props**: `audioUrl: string`, `segments: AudioSegment[]`, `onSegmentChange: (segmentId: string) => void`
**Features**: Play/pause, seek, chapter navigation, progress bar
**MUI Components**: `Slider`, `IconButton`, `Typography`, `List`, `ListItem`

### 4. ProgressTracker Component
**Purpose**: Show audiobook generation progress
**Props**: `progress: number`, `status: GenerationStatus`, `estimatedTime: number`
**Features**: Progress bar, status messages, cancellation
**MUI Components**: `LinearProgress`, `CircularProgress`, `Alert`, `Button`

## API Integration

### Service Layer Structure
```typescript
// services/api.ts
import axios from 'axios';
import { Character, Voice, GenerationJob } from '../types';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:5000';

const api = axios.create({
  baseURL: API_BASE,
  headers: { 'Content-Type': 'application/json' }
});

export const apiService = {
  detectRoles: (file: File): Promise<Character[]> => 
    api.post('/api/detect-roles', formData),
  getVoices: (): Promise<Voice[]> => 
    api.get('/api/voices'),
  synthesizeAudio: (data: GenerationJob): Promise<{ jobId: string }> => 
    api.post('/api/synthesize', data),
  getProgress: (jobId: string): Promise<{ progress: number, status: string }> => 
    api.get(`/api/progress/${jobId}`)
};
```

### API Endpoints to Integrate
- `POST /api/detect-roles` - Upload manuscript, get character list
- `GET /api/voices` - Fetch available TTS voices
- `POST /api/synthesize` - Generate audiobook with voice assignments
- `GET /api/progress/:jobId` - Check generation progress

## State Management

### Context Structure
```typescript
// context/AppContext.tsx
import { createContext, useContext, useReducer } from 'react';
import { Character, Voice } from '../types';

interface AppState {
  manuscript: File | null;
  characters: Character[];
  voiceAssignments: Record<string, string>;
  audioUrl: string | null;
  generationStatus: 'idle' | 'processing' | 'completed' | 'error';
  progress: number;
}

const initialState: AppState = {
  manuscript: null,
  characters: [],
  voiceAssignments: {},
  audioUrl: null,
  generationStatus: 'idle',
  progress: 0
};
```

### Key Actions
- `UPLOAD_MANUSCRIPT`
- `SET_CHARACTERS`
- `ASSIGN_VOICE`
- `START_GENERATION`
- `UPDATE_PROGRESS`
- `GENERATION_COMPLETE`

## User Flow Implementation

### 1. Upload Flow
```
Home → Upload Page → File Selection → Validation → Character Detection
```

### 2. Voice Assignment Flow
```
Character List → Voice Selection → Preview → Confirmation → Generation
```

### 3. Audio Generation Flow
```
Processing → Progress Tracking → Completion → Audio Player
```

## Component Development Guidelines

### Code Style
- Use functional components with hooks and TypeScript
- Implement proper error boundaries with MUI Alert components
- Follow React best practices (avoid prop drilling, use proper keys)
- Use MUI's sx prop for styling alongside CSS Modules
- Implement proper TypeScript interfaces for all props and state

### File Naming
- Components: PascalCase (e.g., `FileUpload.tsx`)
- Hooks: camelCase with 'use' prefix (e.g., `useAudioPlayer.ts`)
- Services: camelCase (e.g., `apiService.ts`)
- Types: PascalCase (e.g., `types/Character.ts`)
- Styles: match component name (e.g., `FileUpload.module.css`)

### Error Handling
```typescript
// Implement consistent error handling with TypeScript
import { Alert, CircularProgress } from '@mui/material';

const [error, setError] = useState<string | null>(null);
const [loading, setLoading] = useState<boolean>(false);

try {
  setLoading(true);
  const result = await apiService.detectRoles(file);
  // Handle success
} catch (err) {
  setError(err instanceof Error ? err.message : 'An error occurred');
} finally {
  setLoading(false);
}

// Render with MUI components
{loading && <CircularProgress />}
{error && <Alert severity="error">{error}</Alert>}
```

## Required Dependencies

### Core Dependencies
```json
{
  "dependencies": {
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
    "react-router": "^7.0.0",
    "@mui/material": "^7.0.0",
    "@mui/icons-material": "^7.0.0",
    "@emotion/react": "^11.0.0",
    "@emotion/styled": "^11.0.0",
    "axios": "^1.6.0",
    "typescript": "^5.0.0"
  },
  "devDependencies": {
    "@types/react": "^19.0.0",
    "@types/react-dom": "^19.0.0",
    "@types/node": "^20.0.0",
    "eslint": "^8.57.0",
    "prettier": "^3.0.0",
    "@testing-library/react": "^14.0.0",
    "@testing-library/jest-dom": "^6.0.0",
    "vite": "^5.0.0"
  }
}
```

## Development Commands

### Setup
```bash
cd Frontend
# Using Vite (recommended)
npm create vite@latest . -- --template react-ts
# OR using Create React App
npx create-react-app . --template typescript

# Install MUI dependencies
npm install @mui/material @emotion/react @emotion/styled
npm install @mui/icons-material
npm install react-router@7
npm install axios
```

### Development
```bash
npm start          # Start dev server (http://localhost:3000)
npm test           # Run tests
npm run lint       # Run ESLint
npm run lint:fix   # Fix ESLint issues
npm run build      # Production build
```

## Testing Strategy

### Component Testing
- Use React Testing Library
- Test user interactions, not implementation details
- Mock API calls with MSW (Mock Service Worker)

### Test Structure
```typescript
// __tests__/FileUpload.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import FileUpload from '../components/FileUpload/FileUpload';

const theme = createTheme();

const renderWithTheme = (component: React.ReactElement) => {
  return render(
    <ThemeProvider theme={theme}>
      {component}
    </ThemeProvider>
  );
};

test('accepts valid file formats', () => {
  const mockOnFileSelect = jest.fn();
  renderWithTheme(
    <FileUpload 
      onFileSelect={mockOnFileSelect} 
      acceptedFormats={['.md', '.txt']}
      maxSize={10485760}
    />
  );
  // Test implementation
});
```

## Performance Considerations

### Optimization Techniques
- Use React.memo for expensive components
- Implement lazy loading for routes
- Optimize audio file handling (streaming vs. full download)
- Use proper loading states and skeleton screens

### Bundle Optimization
- Code splitting with React.lazy
- Tree shaking for unused code
- Optimize images and assets
- Use production builds for deployment

## Security Guidelines

### File Upload Security
- Validate file types on frontend AND backend
- Limit file sizes (e.g., 10MB max)
- Sanitize file names
- Never execute uploaded content

### API Security
- Use HTTPS in production
- Implement proper CORS headers
- Validate all user inputs
- Handle sensitive data properly

## Deployment Considerations

### Environment Variables
```bash
# .env.development
REACT_APP_API_URL=http://localhost:5000
REACT_APP_MAX_FILE_SIZE=10485760

# .env.production
REACT_APP_API_URL=https://api.etoaudiobook.com
```

### Build Process
- Ensure all environment variables are set
- Test production build locally
- Optimize for CDN delivery
- Configure proper caching headers

## Integration Points

### Backend Communication
- Handle loading states for all API calls
- Implement retry logic for failed requests
- Use proper HTTP status code handling
- Implement request/response interceptors

### Audio Handling
- Support multiple audio formats (MP3, WAV)
- Implement proper audio loading states
- Handle large audio files efficiently
- Provide fallback for unsupported browsers

## Troubleshooting Guide

### Common Issues
1. **CORS errors**: Check backend CORS configuration
2. **File upload failures**: Verify file size and format limits
3. **Audio playback issues**: Check browser compatibility
4. **Build failures**: Ensure all dependencies are installed

### Debug Tools
- React Developer Tools
- Network tab for API debugging
- Console for error tracking
- Performance profiler for optimization

## Next Steps for Implementation

### Phase 1: Basic Setup
1. Initialize React application
2. Set up routing structure
3. Create basic component skeleton
4. Implement file upload functionality

### Phase 2: Core Features
1. Integrate character detection API
2. Build voice assignment interface
3. Implement audio generation flow
4. Create custom audio player

### Phase 3: Polish
1. Add comprehensive error handling
2. Implement loading states
3. Add responsive design
4. Optimize performance

This guide provides the foundation for building a robust, maintainable frontend for the EtoAudioBook application.
