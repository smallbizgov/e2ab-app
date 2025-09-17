from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Project:
    id: str
    name: str
    description: Optional[str]
    user_id: str
    created_at: datetime
    updated_at: datetime
    status: str = "active"

@dataclass
class Manuscript:
    id: str
    project_id: str
    filename: str
    content: str
    upload_url: Optional[str]
    created_at: datetime

@dataclass
class Character:
    id: str
    manuscript_id: str
    name: str
    dialogue_count: int
    voice_id: Optional[str]
    created_at: datetime