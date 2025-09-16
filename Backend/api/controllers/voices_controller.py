from flask import jsonify, request
from services.tts_service import TTSService
from middleware.error_handler import APIError

def get_voices():
    """
    Get available TTS voices
    ---
    tags:
      - Voices
    responses:
      200:
        description: List of available voices
      500:
        description: Server error
    """
    try:
        tts_service = TTSService()
        voices = tts_service.list_voices()
        
        return jsonify({
            "status": "success",
            "data": {
                "voices": voices
            }
        })
    except Exception as e:
        raise APIError(f"Failed to retrieve voices: {str(e)}", 500)
