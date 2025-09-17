#!/usr/bin/env python3
"""Character Analysis MCP Server"""

import json
import re
import sys
from typing import Dict, List, Any

try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
    import mcp.server.stdio
except ImportError:
    print("Error: MCP library not installed. Run: pip install mcp", file=sys.stderr)
    sys.exit(1)

server = Server("character-analysis-mcp")

@server.call_tool()
async def extract_dialogue(arguments: dict) -> list[TextContent]:
    """Extract dialogue with advanced pattern matching"""
    text = arguments.get('text', '')
    
    patterns = [
        r'"([^"]+)"',  # Quoted dialogue
        r'\'([^\']+)\'',  # Single quoted
        r'\*\*([^*]+):\*\*\s*(.+?)(?=\n\*\*|\n\n|\Z)'  # Markdown format
    ]
    
    dialogue_segments = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.DOTALL)
        dialogue_segments.extend(matches)
    
    result = {
        'total_segments': len(dialogue_segments),
        'dialogue_segments': dialogue_segments[:20]  # First 20 segments
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

@server.call_tool()
async def analyze_characters(arguments: dict) -> list[TextContent]:
    """Analyze character personalities and traits"""
    characters = arguments.get('characters', [])
    
    analyzed = []
    for char in characters:
        name = char.get('name', '')
        dialogue = char.get('sample_dialogue', [])
        
        # Simple personality analysis based on dialogue patterns
        traits = []
        if any('!' in d for d in dialogue):
            traits.append('excitable')
        if any('?' in d for d in dialogue):
            traits.append('inquisitive')
        if any(word in ' '.join(dialogue).lower() for word in ['please', 'thank', 'sorry']):
            traits.append('polite')
        
        analyzed.append({
            'name': name,
            'personality_traits': traits,
            'dialogue_style': 'formal' if any(len(d.split()) > 10 for d in dialogue) else 'casual'
        })
    
    result = {
        'characters_analyzed': len(analyzed),
        'analysis': analyzed
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

@server.call_tool()
async def suggest_voices(arguments: dict) -> list[TextContent]:
    """AI-powered voice matching based on character analysis"""
    character = arguments.get('character', {})
    
    name = character.get('name', '')
    traits = character.get('personality_traits', [])
    
    voice_map = {
        'excitable': 'en-US-Neural2-G',  # Young female
        'inquisitive': 'en-US-Neural2-I',  # Young male
        'polite': 'en-US-Neural2-F',  # Professional female
        'formal': 'en-US-Neural2-J'  # Mature male
    }
    
    suggested_voice = 'en-US-Neural2-H'  # Default neutral
    confidence = 0.5
    
    for trait in traits:
        if trait in voice_map:
            suggested_voice = voice_map[trait]
            confidence = 0.8
            break
    
    result = {
        'character': name,
        'suggested_voice': suggested_voice,
        'confidence': confidence,
        'reasoning': f"Based on traits: {', '.join(traits)}"
    }
    
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

server.list_tools = lambda: [
    Tool(
        name="extract_dialogue",
        description="Extract dialogue with advanced pattern matching",
        inputSchema={
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Text to extract dialogue from"}
            },
            "required": ["text"]
        }
    ),
    Tool(
        name="analyze_characters",
        description="Analyze character personalities and traits",
        inputSchema={
            "type": "object",
            "properties": {
                "characters": {
                    "type": "array",
                    "items": {"type": "object"},
                    "description": "Characters to analyze"
                }
            },
            "required": ["characters"]
        }
    ),
    Tool(
        name="suggest_voices",
        description="AI-powered voice matching",
        inputSchema={
            "type": "object",
            "properties": {
                "character": {"type": "object", "description": "Character data with traits"}
            },
            "required": ["character"]
        }
    )
]

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())