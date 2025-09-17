from flask import Blueprint, jsonify
from api.controllers.voices_controller import get_voices
from api.controllers.roles_controller import detect_roles
from api.controllers.synthesis_controller import synthesize_audio
from api.controllers.project_controller import (
    create_project, get_project, get_projects, update_project, delete_project
)
from api.controllers.manuscript_controller import (
    upload_manuscript, get_manuscripts, get_manuscript, detect_characters, get_characters
)
from api.routes.auth_routes import auth_bp

# Create blueprint
api_bp = Blueprint('api', __name__)

# Register blueprints
api_bp.register_blueprint(auth_bp, url_prefix='/auth')

# Voices endpoints
api_bp.route('/voices', methods=['GET'])(get_voices)

# Roles detection endpoints
api_bp.route('/detect-roles', methods=['POST'])(detect_roles)

# Audio synthesis endpoints
api_bp.route('/synthesize', methods=['POST'])(synthesize_audio)

# Project management endpoints
api_bp.route('/projects', methods=['GET'])(get_projects)
api_bp.route('/projects', methods=['POST'])(create_project)
api_bp.route('/projects/<project_id>', methods=['GET'])(get_project)
api_bp.route('/projects/<project_id>', methods=['PUT'])(update_project)
api_bp.route('/projects/<project_id>', methods=['DELETE'])(delete_project)

# Manuscript endpoints
api_bp.route('/projects/<project_id>/manuscripts', methods=['POST'])(upload_manuscript)
api_bp.route('/projects/<project_id>/manuscripts', methods=['GET'])(get_manuscripts)
api_bp.route('/projects/<project_id>/manuscripts/<manuscript_id>', methods=['GET'])(get_manuscript)
api_bp.route('/projects/<project_id>/manuscripts/<manuscript_id>/characters', methods=['POST'])(detect_characters)
api_bp.route('/projects/<project_id>/manuscripts/<manuscript_id>/characters', methods=['GET'])(get_characters)


# API documentation endpoint
@api_bp.route('/docs', methods=['GET'])
def get_docs():
    """Return API documentation"""
    return jsonify({
        "api_version": "1.0.0",
        "documentation_url": "/api/v1/swagger"
    })
