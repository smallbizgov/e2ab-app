from firebase_functions import https_fn
import json

@https_fn.on_request()
def test_cors(req: https_fn.Request) -> https_fn.Response:
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Content-Type': 'application/json'
    }
    
    if req.method == 'OPTIONS':
        return https_fn.Response('', status=200, headers=headers)
    
    return https_fn.Response(
        json.dumps({'message': 'CORS test successful'}),
        status=200,
        headers=headers
    )