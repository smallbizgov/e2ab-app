from flask import jsonify, request
from services.manuscript_service import ManuscriptService
from services.character_service import CharacterService
from middleware.error_handler import APIError, ValidationError

manuscript_service = ManuscriptService()
character_service = CharacterService()

def upload_manuscript(project_id):
    if 'file' not in request.files:
        raise ValidationError("No file provided")
    
    file = request.files['file']
    if not file.filename:
        raise ValidationError("No file selected")
    
    try:
        content = file.read().decode('utf-8')
        manuscript = manuscript_service.upload_manuscript(
            project_id=project_id,
            filename=file.filename,
            content=content
        )
        
        return jsonify({
            "status": "success",
            "data": {
                "manuscript": {
                    "id": manuscript.id,
                    "filename": manuscript.filename,
                    "upload_url": manuscript.upload_url,
                    "created_at": manuscript.created_at.isoformat()
                }
            }
        }), 201
    except Exception as e:
        raise APIError(f"Failed to upload manuscript: {str(e)}", 500)

def get_manuscripts(project_id):
    try:
        manuscripts = manuscript_service.get_project_manuscripts(project_id)
        
        return jsonify({
            "status": "success",
            "data": {
                "manuscripts": [{
                    "id": m.id,
                    "filename": m.filename,
                    "upload_url": m.upload_url,
                    "created_at": m.created_at.isoformat()
                } for m in manuscripts]
            }
        })
    except Exception as e:
        raise APIError(f"Failed to get manuscripts: {str(e)}", 500)

def get_manuscript(project_id, manuscript_id):
    try:
        manuscript = manuscript_service.get_manuscript(manuscript_id)
        if not manuscript:
            raise APIError("Manuscript not found", 404)
        
        return jsonify({
            "status": "success",
            "data": {
                "manuscript": {
                    "id": manuscript.id,
                    "filename": manuscript.filename,
                    "content": manuscript.content,
                    "upload_url": manuscript.upload_url,
                    "created_at": manuscript.created_at.isoformat()
                }
            }
        })
    except Exception as e:
        raise APIError(f"Failed to get manuscript: {str(e)}", 500)

def detect_characters(project_id, manuscript_id):
    try:
        manuscript = manuscript_service.get_manuscript(manuscript_id)
        if not manuscript:
            raise APIError("Manuscript not found", 404)
        
        characters = character_service.detect_characters(manuscript_id, manuscript.content)
        
        return jsonify({
            "status": "success",
            "data": {
                "characters": [{
                    "id": c.id,
                    "name": c.name,
                    "dialogue_count": c.dialogue_count,
                    "voice_id": c.voice_id
                } for c in characters]
            }
        }), 202
    except Exception as e:
        raise APIError(f"Failed to detect characters: {str(e)}", 500)

def get_characters(project_id, manuscript_id):
    try:
        characters = character_service.get_manuscript_characters(manuscript_id)
        
        return jsonify({
            "status": "success",
            "data": {
                "characters": [{
                    "id": c.id,
                    "name": c.name,
                    "dialogue_count": c.dialogue_count,
                    "voice_id": c.voice_id
                } for c in characters]
            }
        })
    except Exception as e:
        raise APIError(f"Failed to get characters: {str(e)}", 500)