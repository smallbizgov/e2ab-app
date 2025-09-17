from typing import Tuple
from flask import Blueprint, request
from middleware.error_handler import ValidationError, APIError

# Blueprint for authentication routes
auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/auth/register', methods=['POST'])
def register_user() -> Tuple[dict, int]:
    """Register a new user (placeholder)
    ---
    tags:
      - Auth
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [email, password]
          properties:
            email:
              type: string
            password:
              type: string
    responses:
      201:
        description: User registered
      400:
        description: Invalid request
      501:
        description: Not implemented
    """
    data = request.get_json() or {}

    # Minimal validation (keeps behavior aligned with existing ValidationError)
    missing = [field for field in ("email", "password") if field not in data]
    if missing:
        raise ValidationError(
            f"Missing required field(s): {', '.join(missing)}"
        )

    # Standardized via global error handler
    raise APIError("Auth registration is not yet implemented", status_code=501)


@auth_bp.route('/auth/login', methods=['POST'])
def login_user() -> Tuple[dict, int]:
    """Authenticate user and return a token (placeholder)
    ---
    tags:
      - Auth
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [email, password]
          properties:
            email:
              type: string
            password:
              type: string
    responses:
      200:
        description: Authenticated
      400:
        description: Invalid request
      501:
        description: Not implemented
    """
    data = request.get_json() or {}

    missing = [field for field in ("email", "password") if field not in data]
    if missing:
        raise ValidationError(
            f"Missing required field(s): {', '.join(missing)}"
        )

    # Standardized via global error handler
    raise APIError("Auth login is not yet implemented", status_code=501)
