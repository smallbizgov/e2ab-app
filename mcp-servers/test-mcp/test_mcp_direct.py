#!/usr/bin/env python3
"""Direct test of Character Analysis MCP server"""

import asyncio
import json
import sys
import os

# Add the MCP server path
sys.path.append('mcp-servers/character-analysis-mcp')

try:
    from server import server
except ImportError as e:
    print(f"Failed to import MCP server: {e}")
    sys.exit(1)

MANUSCRIPT_TEXT = """
**Luther (thought):**
"Another night, another load. Same shit, different highway. Brokers lining their pockets while I rot behind the wheel."

**Luther (spoken):**
"Ah, fuck me sideways. Scales again. Goddamn DOT clipboard-cock suckers never sleep."

**Other Voice (demon, whispering):**
"Luuuther Kane…"

**Luther (spoken):**
"Fuck you! You hear me? You diesel-sucking son of a bitch, fuck you!"

**Narration:**
The highway stretched black and endless, a scar carved across America's back.
"""

async def test_mcp_server():
    """Test the actual MCP server tools"""
    
    print("Testing Character Analysis MCP Server Direct")
    print("=" * 50)
    
    # Test extract_dialogue
    print("\n1. Testing extract_dialogue...")
    try:
        result = await server.call_tool('extract_dialogue', {'text': MANUSCRIPT_TEXT})
        print("Result:", result[0].text if result else "No result")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test analyze_characters
    print("\n2. Testing analyze_characters...")
    try:
        characters = [
            {
                'name': 'Luther',
                'sample_dialogue': [
                    "Another night, another load. Same shit, different highway.",
                    "Ah, fuck me sideways. Scales again.",
                    "Fuck you! You hear me?"
                ]
            },
            {
                'name': 'Other Voice',
                'sample_dialogue': [
                    "Luuuther Kane…"
                ]
            }
        ]
        
        result = await server.call_tool('analyze_characters', {'characters': characters})
        print("Result:", result[0].text if result else "No result")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test suggest_voices
    print("\n3. Testing suggest_voices...")
    try:
        character = {
            'name': 'Luther',
            'personality_traits': ['aggressive', 'excitable']
        }
        
        result = await server.call_tool('suggest_voices', {'character': character})
        print("Result:", result[0].text if result else "No result")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_mcp_server())