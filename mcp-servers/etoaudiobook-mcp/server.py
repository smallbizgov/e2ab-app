#!/usr/bin/env python3
"""
EtoAudioBook MCP Server
Specialized MCP server for audiobook generation workflow
"""

import json
import re
import sys
from typing import Dict, List, Optional, Any
from pathlib import Path

try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent, ImageContent, EmbeddedResource
    import mcp.server.stdio
except ImportError:
    print("Error: MCP library not installed. Run: pip install mcp", file=sys.stderr)
    sys.exit(1)

# Initialize the MCP server
server = Server("etoaudiobook-mcp")

class CharacterDetector:
    """Character detection and dialogue extraction from markdown text"""
    
    @staticmethod
    def extract_characters(text: str) -> List[Dict[str, Any]]:
        """Extract character names and their dialogue from markdown text"""
        # Pattern matches: **Character Name:** dialogue
        pattern = r'\*\*([^*]+):\*\*\s*(.+?)(?=\n\*\*|\n\n|\Z)'
        matches = re.findall(pattern, text, re.DOTALL | re.MULTILINE)
        
        characters = {}
        for name, dialogue in matches:
            name = name.strip()
            dialogue = dialogue.strip()
            
            if name not in characters:
                characters[name] = {
                    'name': name,
                    'dialogue_count': 0,
                    'total_words': 0,
                    'sample_dialogue': [],
                    'voice_assigned': None
                }
            
            characters[name]['dialogue_count'] += 1
            characters[name]['total_words'] += len(dialogue.split())
            
            # Keep first 3 dialogue samples for voice assignment
            if len(characters[name]['sample_dialogue']) < 3:
                characters[name]['sample_dialogue'].append(dialogue[:200])
        
        return list(characters.values())

class VoiceLibrary:
    """Manage available TTS voices and character assignments"""
    
    def __init__(self):
        self.available_voices = {
            'male': [
                {'name': 'en-US-Neural2-A', 'description': 'Male, authoritative'},
                {'name': 'en-US-Neural2-D', 'description': 'Male, warm'},
                {'name': 'en-US-Neural2-I', 'description': 'Male, young'},
                {'name': 'en-US-Neural2-J', 'description': 'Male, mature'}
            ],
            'female': [
                {'name': 'en-US-Neural2-C', 'description': 'Female, clear'},
                {'name': 'en-US-Neural2-E', 'description': 'Female, friendly'},
                {'name': 'en-US-Neural2-F', 'description': 'Female, professional'},
                {'name': 'en-US-Neural2-G', 'description': 'Female, young'}
            ],
            'neutral': [
                {'name': 'en-US-Neural2-H', 'description': 'Neutral, narrator'}
            ]
        }
    
    def suggest_voice(self, character_name: str, dialogue_samples: List[str]) -> Dict[str, Any]:
        """Suggest appropriate voice for character based on name and dialogue"""
        # Simple heuristics for voice assignment
        name_lower = character_name.lower()
        
        # Check for obvious gender indicators
        male_indicators = ['mr', 'sir', 'king', 'lord', 'father', 'dad', 'brother', 'son']
        female_indicators = ['mrs', 'ms', 'miss', 'queen', 'lady', 'mother', 'mom', 'sister', 'daughter']
        
        is_male = any(indicator in name_lower for indicator in male_indicators)
        is_female = any(indicator in name_lower for indicator in female_indicators)
        
        if is_male:
            voice_category = 'male'
        elif is_female:
            voice_category = 'female'
        else:
            # Default to neutral or make educated guess
            voice_category = 'neutral' if 'narrator' in name_lower else 'male'
        
        # Select first available voice from category
        voices = self.available_voices.get(voice_category, self.available_voices['neutral'])
        suggested_voice = voices[0] if voices else self.available_voices['neutral'][0]
        
        return {
            'character': character_name,
            'suggested_voice': suggested_voice,
            'category': voice_category,
            'confidence': 0.8 if (is_male or is_female) else 0.5
        }

# MCP Tool Implementations

@server.call_tool()
async def detect_characters(arguments: dict) -> list[TextContent]:
    """Extract character roles from markdown text"""
    text = arguments.get('text', '')
    if not text:
        return [TextContent(type="text", text="Error: No text provided")]
    
    try:
        detector = CharacterDetector()
        characters = detector.extract_characters(text)
        
        result = {
            'characters_found': len(characters),
            'characters': characters
        }
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    except Exception as e:
        return [TextContent(type="text", text=f"Error detecting characters: {str(e)}")]

@server.call_tool()
async def assign_voices(arguments: dict) -> list[TextContent]:
    """Map characters to TTS voices"""
    characters = arguments.get('characters', [])
    if not characters:
        return [TextContent(type="text", text="Error: No characters provided")]
    
    try:
        voice_lib = VoiceLibrary()
        assignments = []
        
        for character in characters:
            if isinstance(character, dict):
                name = character.get('name', '')
                dialogue_samples = character.get('sample_dialogue', [])
                
                assignment = voice_lib.suggest_voice(name, dialogue_samples)
                assignments.append(assignment)
        
        result = {
            'voice_assignments': assignments,
            'total_assignments': len(assignments)
        }
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    except Exception as e:
        return [TextContent(type="text", text=f"Error assigning voices: {str(e)}")]

@server.call_tool()
async def voice_library(arguments: dict) -> list[TextContent]:
    """Get available TTS voices"""
    try:
        voice_lib = VoiceLibrary()
        
        result = {
            'available_voices': voice_lib.available_voices,
            'total_voices': sum(len(voices) for voices in voice_lib.available_voices.values())
        }
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
    except Exception as e:
        return [TextContent(type="text", text=f"Error retrieving voice library: {str(e)}")]

@server.call_tool()
async def manage_chapters(arguments: dict) -> list[TextContent]:
    """Handle chapter-based processing"""
    chapters = arguments.get('chapters', [])
    operation = arguments.get('operation', 'analyze')
    
    try:
        if operation == 'analyze':
            result = {
                'total_chapters': len(chapters),
                'chapters_analyzed': []
            }
            
            for i, chapter in enumerate(chapters):
                if isinstance(chapter, dict):
                    chapter_analysis = {
                        'chapter_number': i + 1,
                        'title': chapter.get('title', f'Chapter {i + 1}'),
                        'word_count': len(chapter.get('content', '').split()),
                        'estimated_duration_minutes': len(chapter.get('content', '').split()) / 150  # ~150 words per minute
                    }
                    result['chapters_analyzed'].append(chapter_analysis)
            
            return [TextContent(type="text", text=json.dumps(result, indent=2))]
        
        elif operation == 'split':
            # Split long text into chapters
            text = arguments.get('text', '')
            chapter_markers = re.findall(r'(Chapter \d+|CHAPTER \d+)', text, re.IGNORECASE)
            
            result = {
                'chapters_found': len(chapter_markers),
                'chapter_titles': chapter_markers
            }
            
            return [TextContent(type="text", text=json.dumps(result, indent=2))]
        
        else:
            return [TextContent(type="text", text=f"Error: Unknown operation '{operation}'")]
            
    except Exception as e:
        return [TextContent(type="text", text=f"Error managing chapters: {str(e)}")]

@server.call_tool()
async def synthesize_audio(arguments: dict) -> list[TextContent]:
    """Generate audio synthesis instructions"""
    text = arguments.get('text', '')
    voice = arguments.get('voice', 'en-US-Neural2-H')
    character = arguments.get('character', 'Narrator')
    
    if not text:
        return [TextContent(type="text", text="Error: No text provided for synthesis")]
    
    try:
        # Generate synthesis configuration (actual synthesis would be handled by Google Cloud TTS)
        synthesis_config = {
            'text': text,
            'voice': voice,
            'character': character,
            'audio_config': {
                'audio_encoding': 'MP3',
                'sample_rate_hertz': 24000,
                'speaking_rate': 1.0,
                'pitch': 0.0,
                'volume_gain_db': 0.0
            },
            'estimated_duration_seconds': len(text.split()) / 2.5,  # ~2.5 words per second
            'file_size_estimate_mb': len(text) * 0.001  # Rough estimate
        }
        
        return [TextContent(type="text", text=json.dumps(synthesis_config, indent=2))]
    except Exception as e:
        return [TextContent(type="text", text=f"Error preparing synthesis: {str(e)}")]

# Register available tools
server.list_tools = lambda: [
    Tool(
        name="detect_characters",
        description="Extract character roles from markdown text using **Character Name:** pattern",
        inputSchema={
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Markdown text to analyze for characters"}
            },
            "required": ["text"]
        }
    ),
    Tool(
        name="assign_voices",
        description="Map characters to appropriate TTS voices based on character analysis",
        inputSchema={
            "type": "object",
            "properties": {
                "characters": {
                    "type": "array",
                    "description": "Array of character objects from detect_characters",
                    "items": {"type": "object"}
                }
            },
            "required": ["characters"]
        }
    ),
    Tool(
        name="voice_library",
        description="Get available TTS voices organized by gender and characteristics",
        inputSchema={
            "type": "object",
            "properties": {},
            "required": []
        }
    ),
    Tool(
        name="manage_chapters",
        description="Handle chapter-based processing including analysis and splitting",
        inputSchema={
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": ["analyze", "split"],
                    "description": "Operation to perform on chapters"
                },
                "chapters": {
                    "type": "array",
                    "description": "Array of chapter objects (for analyze operation)",
                    "items": {"type": "object"}
                },
                "text": {
                    "type": "string",
                    "description": "Text to split into chapters (for split operation)"
                }
            },
            "required": ["operation"]
        }
    ),
    Tool(
        name="synthesize_audio",
        description="Generate audio synthesis configuration for Google Cloud TTS",
        inputSchema={
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Text to synthesize"},
                "voice": {"type": "string", "description": "TTS voice name"},
                "character": {"type": "string", "description": "Character name for this audio"}
            },
            "required": ["text"]
        }
    )
]

async def main():
    """Run the MCP server"""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())