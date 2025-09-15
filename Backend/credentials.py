"""
Google Cloud Credentials - Secure Environment Variables Approach
"""
import os
import json
import logging
from typing import Optional, Dict, Any


logger = logging.getLogger(__name__)


def get_credentials() -> Optional[Dict[str, Any]]:
    """
    Get credentials from environment variables (SECURE)
    
    Returns:
        Dict containing service account credentials or None for ADC
        
    Raises:
        ValueError: If credentials are malformed
        FileNotFoundError: If credential file doesn't exist
    """
    try:
        # Option 1: Use GOOGLE_APPLICATION_CREDENTIALS file path
        creds_path = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS')
        if creds_path:
            if not os.path.exists(creds_path):
                raise FileNotFoundError(
                    f"Credential file not found: {creds_path}"
                )
            with open(creds_path, 'r', encoding='utf-8') as f:
                credentials = json.load(f)
                _validate_credentials(credentials)
                logger.info("Loaded credentials from file")
                return credentials
        
        # Option 2: Use JSON string from environment variable
        creds_json = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS_JSON')
        if creds_json:
            credentials = json.loads(creds_json)
            _validate_credentials(credentials)
            logger.info("Loaded credentials from JSON string")
            return credentials
        
        # Option 3: Individual environment variables
        required_keys = [
            'GOOGLE_PROJECT_ID', 'GOOGLE_PRIVATE_KEY', 'GOOGLE_CLIENT_EMAIL'
        ]
        if all(os.environ.get(key) for key in required_keys):
            private_key = os.environ.get('GOOGLE_PRIVATE_KEY', '')
            if '\\n' in private_key:
                private_key = private_key.replace('\\n', '\n')
            
            client_email = os.environ.get('GOOGLE_CLIENT_EMAIL', '')
            credentials = {
                "type": "service_account",
                "project_id": os.environ.get('GOOGLE_PROJECT_ID'),
                "private_key_id": os.environ.get('GOOGLE_PRIVATE_KEY_ID'),
                "private_key": private_key,
                "client_email": client_email,
                "client_id": os.environ.get('GOOGLE_CLIENT_ID'),
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "auth_provider_x509_cert_url": (
                    "https://www.googleapis.com/oauth2/v1/certs"
                ),
                "client_x509_cert_url": (
                    "https://www.googleapis.com/robot/v1/metadata/x509/"
                    f"{client_email.replace('@', '%40')}"
                ),
                "universe_domain": "googleapis.com"
            }
            _validate_credentials(credentials)
            logger.info("Loaded credentials from environment variables")
            return credentials
        
        # Fallback: Use Application Default Credentials
        logger.warning(
            "No explicit credentials found. Using Application Default "
            "Credentials. Ensure gcloud is configured or running on GCP."
        )
        return None
        
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON in credentials: {e}")
        raise ValueError(f"Malformed credential JSON: {e}")
    except Exception as e:
        logger.error(f"Error loading credentials: {e}")
        raise


def _validate_credentials(credentials: Dict[str, Any]) -> None:
    """
    Validate that credentials contain required fields.

    Args:
        credentials: Dictionary containing service account credentials

    Raises:
        ValueError: If required fields are missing or invalid
    """
    if not credentials:
        raise ValueError("Credentials dictionary cannot be None or empty")

    required_fields = [
        'type', 'project_id', 'private_key', 'client_email'
    ]

    def _is_field_invalid(value: Any) -> bool:
        """Check if a field value is invalid."""
        if not value:
            return True
        if isinstance(value, str):
            return value.strip() == ''
        return False

    # Use get() to safely access fields and check validity
    missing_fields = [
        field for field in required_fields
        if _is_field_invalid(credentials.get(field))
    ]

    if missing_fields:
        raise ValueError(
            f"Missing or invalid required credential fields: {missing_fields}"
        )

    if credentials.get('type') != 'service_account':
        raise ValueError(
            "Invalid credential type. Expected 'service_account'"
        )


def get_project_id() -> Optional[str]:
    """
    Get the Google Cloud project ID.
    
    Returns:
        Project ID string or None if not found
    """
    # Try environment variable first
    project_id = os.environ.get('GOOGLE_PROJECT_ID')
    if project_id:
        return project_id
    
    # Try to get from credentials
    try:
        credentials = get_credentials()
        if credentials:
            return credentials.get('project_id')
    except Exception as e:
        logger.warning(f"Could not get project ID from credentials: {e}")
        pass
    
    return None
