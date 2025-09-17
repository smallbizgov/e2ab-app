
from firebase_functions import https_fn
from firebase_functions.options import set_global_options
from firebase_admin import initialize_app, firestore
import json
from character_extraction import extract_characters
from google_tts import GoogleTTSProvider


set_global_options(max_instances=10)
initialize_app()


@https_fn.on_request()
def voices(req: https_fn.Request) -> https_fn.Response:
    """Get available English Text-to-Speech voices with filtering.

    Query params (optional):
    - engine: neural2|wavenet|standard (comma-separated allowed)
    - locales: en-US,en-GB,... (comma-separated)
    - gender: MALE|FEMALE|NEUTRAL
    """

    # Handle preflight OPTIONS request
    if req.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response('', status=204, headers=headers)

    try:
        params = req.args or {}
        engine_param = params.get('engine')  # e.g., "neural2,wavenet"
        locales_param = params.get('locales')  # e.g., "en-US,en-GB"
        gender_param = params.get('gender')  # e.g., "FEMALE"

        engines = [e.strip() for e in engine_param.split(',')] \
            if engine_param else None
        locales = [loc.strip() for loc in locales_param.split(',')] \
            if locales_param else None
        gender = gender_param.strip() if gender_param else None

        provider = GoogleTTSProvider()
        voices_list = provider.list_voices(
            language_prefix='en',
            engines=engines,
            locales=locales,
            gender=gender,
        )

        # Include summary counts
        counts = {
            'total': len(voices_list),
            'by_engine': {},
            'by_locale': {},
        }
        for v in voices_list:
            engine = v['engine']
            counts['by_engine'][engine] = (
                counts['by_engine'].get(engine, 0) + 1
            )
            for lc in v.get('language_codes', []):
                counts['by_locale'][lc] = counts['by_locale'].get(lc, 0) + 1

        payload = {
            'count': counts,
            'voices': voices_list,
        }

        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        }

        return https_fn.Response(
            json.dumps(payload),
            status=200,
            headers=headers
        )

    except Exception as e:
        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        }
        return https_fn.Response(
            json.dumps({'error': str(e)}),
            status=500,
            headers=headers
        )


@https_fn.on_request()
def projects(req: https_fn.Request) -> https_fn.Response:
    """Get all projects from Firestore."""
    try:
        db = firestore.client()
        projects_ref = db.collection('projects').stream()
        projects_list = [doc.to_dict() for doc in projects_ref]
        headers = {
            'Content-Type': 'application/json',
        }
        return https_fn.Response(
            json.dumps(projects_list),
            status=200,
            headers=headers
        )
    except Exception as e:
        headers = {
            'Content-Type': 'application/json',
        }
        return https_fn.Response(
            json.dumps({'error': str(e)}),
            status=500,
            headers=headers
        )


@https_fn.on_request()
def detect_roles(req: https_fn.Request) -> https_fn.Response:
    """Extract character roles from uploaded manuscript"""
    import logging
    logging.info(f"detect_roles called with method: {req.method}")
    logging.info(
        f"Content-Type header: {req.headers.get('Content-Type', 'Not set')}"
    )

    # Handle preflight OPTIONS request
    if req.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response('', status=200, headers=headers)

    if req.method != 'POST':
        logging.warning(f"Invalid method: {req.method}")
        return https_fn.Response('Method not allowed', status=405)

    try:
        import base64
        import json

        logging.info("Attempting to parse request data")

        # Check if it's multipart form data
        content_type = req.headers.get('Content-Type', '')
        is_multipart = 'multipart/form-data' in content_type
        logging.info(f"Is multipart: {is_multipart}")

        if is_multipart:
            logging.info("Handling multipart form data")
            # Handle multipart form data
            files = req.files
            logging.info(
                f"Files received: {list(files.keys()) if files else 'None'}"
            )

            if 'file' not in files:
                logging.error("No 'file' field in multipart data")
                return https_fn.Response(
                    'No file provided in form data', status=400
                )

            file = files['file']
            if hasattr(file, 'read'):
                file_content = file.read()
                file_name = file.filename or 'uploaded_file'
                logging.info(
                    f"File received: {file_name}, "
                    f"size: {len(file_content)} bytes"
                )
            else:
                logging.error("File object doesn't have read method")
                return https_fn.Response('Invalid file format', status=400)
        else:
            # Try JSON parsing (original logic)
            logging.info("Attempting JSON parsing")
            request_data = req.get_json()
            logging.info(f"Request data parsed: {request_data is not None}")

            if not request_data:
                logging.error("No JSON data provided")
                return https_fn.Response('No data provided', status=400)

            # Extract file data
            file_content_b64 = request_data.get('fileContent')
            file_name = request_data.get('fileName')

            logging.info(
                f"fileContent present: {file_content_b64 is not None}"
            )
            logging.info(f"fileName present: {file_name is not None}")

            if not file_content_b64 or not file_name:
                logging.error(
                    "Missing fileContent or fileName in JSON data"
                )
                return https_fn.Response('Missing file data', status=400)

            # Decode base64 file content
            file_content = base64.b64decode(file_content_b64)
            logging.info(
                f"Decoded file content length: {len(file_content)} bytes"
            )

        # Convert to text
        text = file_content.decode('utf-8')
        logging.info(f"Text length: {len(text)} characters")
        logging.info(f"First 200 chars of text: {text[:200]}")

        # Extract characters (placeholder implementation)
        logging.info("Extracting characters...")
        characters = extract_characters(text)
        logging.info(
            f"Extracted {len(characters)} characters: "
            f"{[c['name'] for c in characters]}"
        )

        # Store in Firestore
        logging.info("Storing in Firestore...")
        db = firestore.client()
        project_ref = db.collection('projects').add({
            'fileName': file_name,
            'text': text,
            'characters': characters,
            'created_at': firestore.SERVER_TIMESTAMP,
            'status': 'characters_detected'
        })
        logging.info(f"Stored project with ID: {project_ref[1].id}")

        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
        return https_fn.Response(
            json.dumps({
                'projectId': project_ref[1].id,
                'characters': characters
            }),
            status=200,
            headers=headers
        )
    except Exception as e:
        headers = {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        }
        return https_fn.Response(
            json.dumps({'error': str(e)}),
            status=500,
            headers=headers
        )
