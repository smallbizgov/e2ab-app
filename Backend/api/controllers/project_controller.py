from flask import jsonify, request
from services.project_service import ProjectService
from middleware.error_handler import APIError, ValidationError

project_service = ProjectService()

def create_project():
    data = request.get_json() or {}
    
    if not data.get('name'):
        raise ValidationError("Project name is required")
    
    try:
        project = project_service.create_project(
            name=data['name'],
            description=data.get('description', ''),
            user_id=data.get('user_id', 'default_user')  # TODO: Get from auth
        )
        
        return jsonify({
            "status": "success",
            "data": {
                "project": {
                    "id": project.id,
                    "name": project.name,
                    "description": project.description,
                    "created_at": project.created_at.isoformat()
                }
            }
        }), 201
    except Exception as e:
        raise APIError(f"Failed to create project: {str(e)}", 500)

def get_project(project_id):
    try:
        project = project_service.get_project(project_id)
        if not project:
            raise APIError("Project not found", 404)
        
        return jsonify({
            "status": "success",
            "data": {
                "project": {
                    "id": project.id,
                    "name": project.name,
                    "description": project.description,
                    "created_at": project.created_at.isoformat(),
                    "updated_at": project.updated_at.isoformat()
                }
            }
        })
    except Exception as e:
        raise APIError(f"Failed to get project: {str(e)}", 500)

def get_projects():
    try:
        user_id = request.args.get('user_id', 'default_user')  # TODO: Get from auth
        projects = project_service.get_user_projects(user_id)
        
        return jsonify({
            "status": "success",
            "data": {
                "projects": [{
                    "id": p.id,
                    "name": p.name,
                    "description": p.description,
                    "created_at": p.created_at.isoformat(),
                    "status": p.status
                } for p in projects]
            }
        })
    except Exception as e:
        raise APIError(f"Failed to get projects: {str(e)}", 500)

def update_project(project_id):
    data = request.get_json() or {}
    
    try:
        # TODO: Implement update logic in service
        return jsonify({
            "status": "success",
            "message": "Project updated successfully"
        })
    except Exception as e:
        raise APIError(f"Failed to update project: {str(e)}", 500)

def delete_project(project_id):
    try:
        # TODO: Implement delete logic in service
        return jsonify({
            "status": "success",
            "message": "Project deleted successfully"
        }), 204
    except Exception as e:
        raise APIError(f"Failed to delete project: {str(e)}", 500)