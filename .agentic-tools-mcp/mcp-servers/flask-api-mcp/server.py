#!/usr/bin/env python3
"""Flask API MCP Server"""

import json
import sys

try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
    import mcp.server.stdio
except ImportError:
    print("Error: MCP library not installed. Run: pip install mcp", file=sys.stderr)
    sys.exit(1)

server = Server("flask-api-mcp")

@server.call_tool()
async def endpoint_generator(arguments: dict) -> list[TextContent]:
    """Generate Flask API endpoint"""
    endpoint = arguments.get('endpoint', '/api/resource')
    method = arguments.get('method', 'GET')
    
    template = f"""@api_bp.route('{endpoint}', methods=['{method}'])
def {endpoint.split('/')[-1]}():
    try:
        # Implementation here
        return jsonify({{"status": "success", "data": {{}}}})
    except Exception as e:
        raise APIError(f"Error: {{str(e)}}", 500)"""
    
    result = {
        'endpoint': endpoint,
        'method': method,
        'code': template
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

@server.call_tool()
async def error_handling(arguments: dict) -> list[TextContent]:
    """Generate standardized error handling"""
    error_type = arguments.get('type', 'validation')
    
    templates = {
        'validation': 'raise ValidationError("Invalid input data")',
        'not_found': 'raise APIError("Resource not found", 404)',
        'unauthorized': 'raise APIError("Unauthorized access", 401)',
        'server_error': 'raise APIError("Internal server error", 500)'
    }
    
    result = {
        'error_type': error_type,
        'code': templates.get(error_type, templates['server_error'])
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

@server.call_tool()
async def api_documentation(arguments: dict) -> list[TextContent]:
    """Generate OpenAPI documentation"""
    endpoint = arguments.get('endpoint', '/api/resource')
    method = arguments.get('method', 'GET')
    
    doc_template = f"""  {endpoint}:
    {method.lower()}:
      summary: {endpoint.split('/')[-1].title()} operation
      responses:
        '200':
          description: Success
        '400':
          description: Bad request
        '500':
          description: Server error"""
    
    result = {
        'endpoint': endpoint,
        'documentation': doc_template
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

server.list_tools = lambda: [
    Tool(
        name="endpoint_generator",
        description="Generate Flask API endpoint code",
        inputSchema={
            "type": "object",
            "properties": {
                "endpoint": {"type": "string", "description": "API endpoint path"},
                "method": {"type": "string", "enum": ["GET", "POST", "PUT", "DELETE"]}
            },
            "required": ["endpoint", "method"]
        }
    ),
    Tool(
        name="error_handling",
        description="Generate standardized error handling",
        inputSchema={
            "type": "object",
            "properties": {
                "type": {"type": "string", "enum": ["validation", "not_found", "unauthorized", "server_error"]}
            },
            "required": ["type"]
        }
    ),
    Tool(
        name="api_documentation",
        description="Generate OpenAPI documentation",
        inputSchema={
            "type": "object",
            "properties": {
                "endpoint": {"type": "string"},
                "method": {"type": "string", "enum": ["GET", "POST", "PUT", "DELETE"]}
            },
            "required": ["endpoint", "method"]
        }
    )
]

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())