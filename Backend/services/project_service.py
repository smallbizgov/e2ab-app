from typing import List, Optional
from datetime import datetime
import uuid
from models.project import Project, Manuscript, Character
from google.cloud import firestore

class ProjectService:
    def __init__(self):
        self.db = firestore.Client()
    
    def create_project(self, name: str, description: str, user_id: str) -> Project:
        project_id = str(uuid.uuid4())
        now = datetime.utcnow()
        
        project = Project(
            id=project_id,
            name=name,
            description=description,
            user_id=user_id,
            created_at=now,
            updated_at=now
        )
        
        self.db.collection('projects').document(project_id).set({
            'name': project.name,
            'description': project.description,
            'user_id': project.user_id,
            'created_at': project.created_at,
            'updated_at': project.updated_at,
            'status': project.status
        })
        
        return project
    
    def get_project(self, project_id: str) -> Optional[Project]:
        doc = self.db.collection('projects').document(project_id).get()
        if not doc.exists:
            return None
        
        data = doc.to_dict()
        return Project(
            id=project_id,
            name=data['name'],
            description=data.get('description'),
            user_id=data['user_id'],
            created_at=data['created_at'],
            updated_at=data['updated_at'],
            status=data.get('status', 'active')
        )
    
    def get_user_projects(self, user_id: str) -> List[Project]:
        docs = self.db.collection('projects').where('user_id', '==', user_id).stream()
        projects = []
        
        for doc in docs:
            data = doc.to_dict()
            projects.append(Project(
                id=doc.id,
                name=data['name'],
                description=data.get('description'),
                user_id=data['user_id'],
                created_at=data['created_at'],
                updated_at=data['updated_at'],
                status=data.get('status', 'active')
            ))
        
        return projects