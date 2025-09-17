# EtoAudioBook API Upgrade Documentation

## Overview

This document outlines the enhanced API design for the EtoAudioBook application. The new API structure provides a comprehensive, RESTful interface that supports all functionality needed for audiobook generation while adding new features to improve scalability, maintainability, and user experience.

## API Paradigm

- **REST API** with JSON payloads
- Versioned endpoints (`/api/v1/...`)
- JWT-based authentication
- Consistent error handling

## Core API Endpoints

### 1. Authentication API

- **POST /api/v1/auth/register** - Register a new user
- **POST /api/v1/auth/login** - Authenticate user and get token

### 2. Projects API

- **GET /api/v1/projects** - Get all projects for the authenticated user
- **POST /api/v1/projects** - Create a new project
- **GET /api/v1/projects/{projectId}** - Get project details
- **PUT /api/v1/projects/{projectId}** - Update project details
- **DELETE /api/v1/projects/{projectId}** - Delete a project

### 3. Manuscripts API

- **POST /api/v1/projects/{projectId}/manuscripts** - Upload a manuscript
- **GET /api/v1/projects/{projectId}/manuscripts** - Get all manuscripts for a project
- **GET /api/v1/projects/{projectId}/manuscripts/{manuscriptId}** - Get manuscript details
- **PUT /api/v1/projects/{projectId}/manuscripts/{manuscriptId}** - Update manuscript
- **DELETE /api/v1/projects/{projectId}/manuscripts/{manuscriptId}** - Delete manuscript

### 4. Character Detection API

- **POST /api/v1/projects/{projectId}/manuscripts/{manuscriptId}/characters** - Detect characters in manuscript
- **GET /api/v1/projects/{projectId}/manuscripts/{manuscriptId}/characters** - Get detected characters
- **PUT /api/v1/projects/{projectId}/manuscripts/{manuscriptId}/characters/{characterId}** - Update character details

### 5. Voice Management API

- **GET /api/v1/voices** - Get available voices
- **POST /api/v1/projects/{projectId}/voice-assignments** - Assign voices to characters
- **GET /api/v1/projects/{projectId}/voice-assignments** - Get voice assignments

### 6. Audio Generation API

- **POST /api/v1/projects/{projectId}/audio-generation** - Generate audiobook
- **GET /api/v1/projects/{projectId}/audio-generation/{jobId}** - Get audio generation status

### 7. Audio Management API

- **GET /api/v1/projects/{projectId}/audio** - Get all generated audio files for a project
- **GET /api/v1/projects/{projectId}/audio/{audioId}** - Get audio file details
- **DELETE /api/v1/projects/{projectId}/audio/{audioId}** - Delete audio file

### 8. Export API

- **POST /api/v1/projects/{projectId}/export** - Export audiobook in different formats
- **GET /api/v1/projects/{projectId}/export/{exportId}** - Get export status

## New Features and Enhancements

1. **Project Management**:
   - Organize audiobooks into projects
   - Track project status and progress

2. **Advanced Character Detection**:
   - AI-assisted character detection for complex manuscripts
   - Manual character editing and merging

3. **Voice Customization**:
   - Fine-tune voice parameters (pitch, speaking rate)
   - Support for multiple TTS providers

4. **Background Processing**:
   - Asynchronous audio generation with status tracking
   - Email notifications when processing is complete

5. **Export Options**:
   - Multiple export formats (MP3, M4B for audiobooks)
   - Metadata inclusion for audiobook players

6. **Analytics**:
   - Track usage metrics
   - Provide insights on processing time and resource usage

## Implementation Recommendations

1. **Backend Technology Stack**:
   - Continue with Flask for the API server
   - Use Firebase for authentication, storage, and Firestore for database
   - Implement Cloud Functions for background processing tasks

2. **Authentication**:
   - Implement JWT-based authentication with refresh tokens
   - Use Firebase Authentication for user management

3. **Error Handling**:
   - Implement consistent error responses with appropriate HTTP status codes
   - Include error codes, messages, and details in the response

4. **Rate Limiting**:
   - Implement rate limiting based on user tiers
   - Consider different limits for different endpoints

5. **Pagination**:
   - Implement cursor-based pagination for list endpoints
   - Include `next_cursor` in response for pagination

6. **Versioning**:
   - Use URL versioning (e.g., `/api/v1/`)
   - Maintain backward compatibility when introducing new versions

7. **Documentation**:
   - Generate OpenAPI/Swagger documentation
   - Include example requests and responses

## Files to Create or Modify

### Backend Files

1. **New API Routes**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\auth_routes.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\project_routes.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\manuscript_routes.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\character_routes.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\voice_routes.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\audio_routes.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\routes\export_routes.py`

2. **New Controllers**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\auth_controller.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\project_controller.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\manuscript_controller.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\character_controller.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\voice_controller.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\audio_controller.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\api\controllers\export_controller.py`

3. **Middleware**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\middleware\auth_middleware.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\middleware\rate_limiter.py`

4. **Models**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\models\project.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\models\manuscript.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\models\character.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\models\voice_assignment.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\models\audio_file.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\models\export_job.py`

5. **Services**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\auth_service.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\project_service.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\manuscript_service.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\character_service.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\voice_service.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\audio_service.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\services\export_service.py`

6. **Utilities**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\utils\jwt_utils.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\utils\pagination.py`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\utils\validation.py`

7. **Configuration**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\config\api_config.py`

8. **Documentation**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Backend\docs\openapi.yaml`

### Frontend Files

1. **API Services**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\api.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\auth-service.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\project-service.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\manuscript-service.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\character-service.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\voice-service.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\audio-service.ts`
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\services\export-service.ts`

2. **Types**:
   - `c:\Users\Clay\source\repos\EtoAudioBook-App\Frontend\src\types\api-types.ts`

## Migration Plan

1. **Phase 1: API Design and Documentation**
   - Create OpenAPI/Swagger specification
   - Document all endpoints and data models

2. **Phase 2: Backend Implementation**
   - Implement authentication and project management
   - Implement manuscript and character detection
   - Implement voice management and audio generation
   - Implement export functionality

3. **Phase 3: Frontend Integration**
   - Update API services to use new endpoints
   - Enhance UI to support new features
   - Implement project management UI

4. **Phase 4: Testing and Deployment**
   - Write unit and integration tests
   - Perform end-to-end testing
   - Deploy to staging environment
   - Deploy to production

## Conclusion

This API upgrade provides a solid foundation for the EtoAudioBook application, enabling better organization, more advanced features, and improved user experience. The modular design allows for easy extension and maintenance as the application evolves.
