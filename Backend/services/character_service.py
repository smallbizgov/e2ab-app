import re
from typing import List, Dict
from datetime import datetime
import uuid
from models.project import Character
from google.cloud import firestore

class CharacterService:
    def __init__(self):
        self.db = firestore.Client()
    
    def detect_characters(self, manuscript_id: str, content: str) -> List[Character]:
        pattern = r'\*\*([^*]+):\*\*\s*(.+?)(?=\n\*\*|\n\n|\Z)'
        matches = re.findall(pattern, content, re.DOTALL | re.MULTILINE)
        
        character_data = {}
        for name, dialogue in matches:
            name = name.strip()
            if name not in character_data:
                character_data[name] = {'dialogue_count': 0}
            character_data[name]['dialogue_count'] += 1
        
        characters = []
        for name, data in character_data.items():
            character_id = str(uuid.uuid4())
            character = Character(
                id=character_id,
                manuscript_id=manuscript_id,
                name=name,
                dialogue_count=data['dialogue_count'],
                voice_id=None,
                created_at=datetime.utcnow()
            )
            
            self.db.collection('characters').document(character_id).set({
                'manuscript_id': manuscript_id,
                'name': name,
                'dialogue_count': data['dialogue_count'],
                'voice_id': None,
                'created_at': character.created_at
            })
            
            characters.append(character)
        
        return characters
    
    def get_manuscript_characters(self, manuscript_id: str) -> List[Character]:
        docs = self.db.collection('characters').where('manuscript_id', '==', manuscript_id).stream()
        return [Character(
            id=doc.id,
            manuscript_id=data['manuscript_id'],
            name=data['name'],
            dialogue_count=data['dialogue_count'],
            voice_id=data.get('voice_id'),
            created_at=data['created_at']
        ) for doc in docs if (data := doc.to_dict())]
    
    def assign_voice(self, character_id: str, voice_id: str) -> bool:
        try:
            self.db.collection('characters').document(character_id).update({
                'voice_id': voice_id,
                'updated_at': datetime.utcnow()
            })
            return True
        except Exception:
            return False