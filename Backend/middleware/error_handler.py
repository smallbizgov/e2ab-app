from flask import jsonify


class APIError(Exception):
    """Base class for API errors"""
    def __init__(self, message, status_code=400, payload=None):
        super().__init__()
        self.message = message
        self.status_code = status_code
        self.payload = payload
    
    def to_dict(self):
        rv = dict(self.payload or ())
        rv['message'] = self.message
        rv['status'] = 'error'
        rv['code'] = self.status_code
        return rv


class ValidationError(APIError):
    """Validation error"""
    def __init__(self, message, payload=None):
        super().__init__(message, 400, payload)


class NotFoundError(APIError):
    """Resource not found error"""
    def __init__(self, message, payload=None):
        super().__init__(message, 404, payload)


class AuthorizationError(APIError):
    """Authorization error"""
    def __init__(self, message, payload=None):
        super().__init__(message, 401, payload)


def register_error_handlers(app):
    """Register error handlers for the application"""
    
    @app.errorhandler(APIError)
    def handle_api_error(error):
        response = jsonify(error.to_dict())
        response.status_code = error.status_code
        return response
    
    @app.errorhandler(404)
    def handle_not_found(error):
        response = jsonify({
            'status': 'error',
            'message': 'Resource not found',
            'code': 404
        })
        response.status_code = 404
        return response
    
    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        response = jsonify({
            'status': 'error',
            'message': 'Method not allowed',
            'code': 405
        })
        response.status_code = 405
        return response
    
    @app.errorhandler(500)
    def handle_internal_server_error(error):
        response = jsonify({
            'status': 'error',
            'message': 'Internal server error',
            'code': 500
        })
        response.status_code = 500
        return response
