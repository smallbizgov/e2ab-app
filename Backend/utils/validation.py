from typing import Dict, Any, List
from middleware.error_handler import ValidationError

def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> None:
    """Validate that all required fields are present and not empty"""
    missing_fields = []
    
    for field in required_fields:
        if field not in data or not data[field] or (isinstance(data[field], str) and not data[field].strip()):
            missing_fields.append(field)
    
    if missing_fields:
        raise ValidationError(f"Missing required fields: {', '.join(missing_fields)}")

def validate_file_extension(filename: str, allowed_extensions: List[str]) -> bool:
    """Validate file extension"""
    if not filename or '.' not in filename:
        return False
    
    extension = filename.rsplit('.', 1)[1].lower()
    return extension in [ext.lower() for ext in allowed_extensions]

def validate_project_data(data: Dict[str, Any]) -> None:
    """Validate project creation data"""
    validate_required_fields(data, ['name'])
    
    if len(data['name'].strip()) < 3:
        raise ValidationError("Project name must be at least 3 characters long")
    
    if len(data['name']) > 100:
        raise ValidationError("Project name must be less than 100 characters")

def validate_manuscript_file(filename: str) -> None:
    """Validate manuscript file"""
    allowed_extensions = ['txt', 'md', 'docx']
    
    if not validate_file_extension(filename, allowed_extensions):
        raise ValidationError(f"File must have one of these extensions: {', '.join(allowed_extensions)}")

def sanitize_input(text: str, max_length: int = 1000) -> str:
    """Sanitize text input"""
    if not isinstance(text, str):
        return ""
    
    # Remove potential harmful characters
    sanitized = text.replace('\r\n', ' ').replace('\n', ' ').replace('\r', ' ')
    
    # Limit length
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    
    return sanitized.strip()