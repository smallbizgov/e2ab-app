from typing import List, Optional
from datetime import datetime
import uuid
from models.project import Manuscript
from google.cloud import firestore, storage

class ManuscriptService:
    def __init__(self):
        self.db = firestore.Client()
        self.storage = storage.Client()
        self.bucket = self.storage.bucket('etoaudiobook-manuscripts')
    
    def upload_manuscript(self, project_id: str, filename: str, content: str) -> Manuscript:
        manuscript_id = str(uuid.uuid4())
        now = datetime.utcnow()
        
        # Upload to Cloud Storage
        blob_name = f"{project_id}/{manuscript_id}/{filename}"
        blob = self.bucket.blob(blob_name)
        blob.upload_from_string(content, content_type='text/plain')
        
        manuscript = Manuscript(
            id=manuscript_id,
            project_id=project_id,
            filename=filename,
            content=content,
            upload_url=blob.public_url,
            created_at=now
        )
        
        # Save metadata to Firestore
        self.db.collection('manuscripts').document(manuscript_id).set({
            'project_id': project_id,
            'filename': filename,
            'upload_url': blob.public_url,
            'created_at': now,
            'word_count': len(content.split())
        })
        
        return manuscript
    
    def get_manuscript(self, manuscript_id: str) -> Optional[Manuscript]:
        doc = self.db.collection('manuscripts').document(manuscript_id).get()
        if not doc.exists:
            return None
        
        data = doc.to_dict()
        
        # Get content from storage
        blob_name = f"{data['project_id']}/{manuscript_id}/{data['filename']}"
        blob = self.bucket.blob(blob_name)
        content = blob.download_as_text() if blob.exists() else ""
        
        return Manuscript(
            id=manuscript_id,
            project_id=data['project_id'],
            filename=data['filename'],
            content=content,
            upload_url=data.get('upload_url'),
            created_at=data['created_at']
        )
    
    def get_project_manuscripts(self, project_id: str) -> List[Manuscript]:
        docs = self.db.collection('manuscripts').where('project_id', '==', project_id).stream()
        manuscripts = []
        
        for doc in docs:
            data = doc.to_dict()
            manuscripts.append(Manuscript(
                id=doc.id,
                project_id=data['project_id'],
                filename=data['filename'],
                content="",  # Don't load content for list view
                upload_url=data.get('upload_url'),
                created_at=data['created_at']
            ))
        
        return manuscripts