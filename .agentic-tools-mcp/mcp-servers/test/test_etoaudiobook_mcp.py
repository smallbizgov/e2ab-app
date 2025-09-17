#!/usr/bin/env python3
"""Test EtoAudioBook MCP server functionality"""

import asyncio
import json
import sys
import os

# Add the MCP server path
sys.path.append('mcp-servers/etoaudiobook-mcp')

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

async def test_etoaudiobook_mcp():
    """Test the EtoAudioBook MCP server tools"""
    
    print("Testing EtoAudioBook MCP Server")
    print("=" * 40)
    
    try:
        from server import CharacterDetector, VoiceLibrary
        
        # Test Character Detection
        print("\n1. Testing Character Detection...")
        detector = CharacterDetector()
        characters = detector.extract_characters(MANUSCRIPT_TEXT)
        
        print(f"Found {len(characters)} characters:")
        for char in characters:
            print(f"  - {char['name']}: {char['dialogue_count']} lines")
            print(f"    Sample: {char['sample_dialogue'][0][:50]}..." if char['sample_dialogue'] else "")
        
        # Test Voice Library
        print("\n2. Testing Voice Library...")
        voice_lib = VoiceLibrary()
        
        for char in characters:
            suggestion = voice_lib.suggest_voice(char['name'], char['sample_dialogue'])
            print(f"  - {char['name']}: {suggestion['suggested_voice']['name']}")
            print(f"    Confidence: {suggestion['confidence']}")
            print(f"    Category: {suggestion['category']}")
        
        # Test Voice Library Listing
        print("\n3. Testing Available Voices...")
        all_voices = voice_lib.available_voices
        for category, voices in all_voices.items():
            print(f"  {category.title()}: {len(voices)} voices")
            for voice in voices[:2]:  # Show first 2
                print(f"    - {voice['name']}: {voice['description']}")
        
        print("\n" + "=" * 40)
        print("EtoAudioBook MCP Test Complete!")
        
        # Summary
        print(f"\nSummary:")
        print(f"  Characters detected: {len(characters)}")
        print(f"  Voice categories: {len(all_voices)}")
        print(f"  Total voices available: {sum(len(voices) for voices in all_voices.values())}")
        
    except ImportError as e:
        print(f"Failed to import MCP server: {e}")
    except Exception as e:
        print(f"Test failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_etoaudiobook_mcp())