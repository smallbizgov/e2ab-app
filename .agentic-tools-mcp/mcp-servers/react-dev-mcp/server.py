#!/usr/bin/env python3
"""React Development MCP Server"""

import json
import sys
from typing import List

try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
    import mcp.server.stdio
except ImportError:
    print("Error: MCP library not installed. Run: pip install mcp", file=sys.stderr)
    sys.exit(1)

server = Server("react-dev-mcp")

@server.call_tool()
async def generate_component(arguments: dict) -> list[TextContent]:
    """Generate React component with TypeScript and MUI"""
    name = arguments.get('name', 'Component')
    props = arguments.get('props', [])
    mui_components = arguments.get('mui_components', [])
    
    imports = ["import React from 'react';"]
    if mui_components:
        imports.append(f"import {{ {', '.join(mui_components)} }} from '@mui/material';")
    
    props_interface = ""
    if props:
        props_interface = f"interface {name}Props {{ {'; '.join(f'{prop}: string' for prop in props)}; }}"
    
    component = f"""const {name}: React.FC<{name}Props if props else ''}> = ({{{', '.join(props)} if props else ''}}) => {{
  return <div><h1>{name} Component</h1></div>;
}};

export default {name};"""
    
    result = {
        'component_name': name,
        'file_name': f'{name}.tsx',
        'code': '\n'.join(imports) + '\n' + props_interface + '\n' + component
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

@server.call_tool()
async def mui_integration(arguments: dict) -> list[TextContent]:
    """Get MUI component suggestions"""
    component_type = arguments.get('type', 'form')
    
    suggestions = {
        'form': ['TextField', 'Button', 'FormControl'],
        'layout': ['Container', 'Grid', 'Box'],
        'navigation': ['AppBar', 'Drawer', 'List'],
        'data': ['Table', 'TableBody', 'TableCell'],
        'feedback': ['Alert', 'Snackbar', 'Dialog']
    }
    
    components = suggestions.get(component_type, [])
    result = {
        'type': component_type,
        'suggested_components': components,
        'import_statement': f"import {{ {', '.join(components)} }} from '@mui/material';"
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

server.list_tools = lambda: [
    Tool(
        name="generate_component",
        description="Generate React component with TypeScript and MUI",
        inputSchema={
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Component name"},
                "props": {"type": "array", "items": {"type": "string"}},
                "mui_components": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["name"]
        }
    ),
    Tool(
        name="mui_integration",
        description="Get MUI component suggestions",
        inputSchema={
            "type": "object",
            "properties": {
                "type": {"type": "string", "enum": ["form", "layout", "navigation", "data", "feedback"]}
            },
            "required": ["type"]
        }
    )
]

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
