from flask import jsonify, request
from services.text_processing_service import TextProcessingService
from middleware.error_handler import APIError, ValidationError

def detect_roles():
    """
    Detect character roles from manuscript text
    ---
    tags:
      - Roles
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - text
          properties:
            text:
              type: string
              description: Manuscript text
    responses:
      200:
        description: Detected character roles
      400:
        description: Invalid request
      500:
        description: Server error
    """
    data = request.get_json()
    
    if not data or 'text' not in data:
        raise ValidationError("Missing required field: text")
    
    try:
        text_processor = TextProcessingService()
        characters = text_processor.detect_roles(data['text'])
        
        return jsonify({
            "status": "success",
            "data": {
                "characters": characters
            }
        })
    except Exception as e:
        raise APIError(f"Failed to detect roles: {str(e)}", 500)
