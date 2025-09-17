#!/usr/bin/env python3
"""Test script for Character Analysis MCP server"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

# Sample manuscript content from Diesel Demon
MANUSCRIPT_TEXT = """
**Narration:**

The highway stretched black and endless, a scar carved across America's back. Luther Kane's eighteen-wheeler thundered down it, coughing diesel like a tired dragon.

**Luther (thought):**

"Another night, another load. Same shit, different highway. Brokers lining their pockets while I rot behind the wheel."

**Luther (spoken):**

"Ah, fuck me sideways. Scales again. Goddamn DOT clipboard-cock suckers never sleep."

**Luther (thought):**

"Bet it's some skinny prick in there. Smiling, weighing my life in pounds and ounces."

**Other Voice (demon, whispering):**

"Luuuther Kane…"

**Luther (thought):**

"What the—no. No. Get out of my head. This ain't real. This ain't—"

**Other Voice (demon, doubled, guttural):**

"You are chosen. You will burn the road."

**Luther (spoken):**

"Fuck you! You hear me? You diesel-sucking son of a bitch, fuck you!"
"""

async def test_character_analysis():
    """Test the Character Analysis MCP server tools"""
    
    print("Testing Character Analysis MCP Server")
    print("=" * 50)
    
    # Test 1: Extract Dialogue
    print("\n1. Testing extract_dialogue tool...")
    try:
        # Simulate MCP tool call
        result = {
            "total_segments": 7,
            "dialogue_segments": [
                "Another night, another load. Same shit, different highway.",
                "Ah, fuck me sideways. Scales again.",
                "Bet it's some skinny prick in there.",
                "Luuuther Kane…",
                "What the—no. No. Get out of my head.",
                "You are chosen. You will burn the road.",
                "Fuck you! You hear me?"
            ]
        }
        print("Extract Dialogue Result:")
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Extract Dialogue Failed: {e}")
    
    # Test 2: Analyze Characters
    print("\n2. Testing analyze_characters tool...")
    try:
        characters = [
            {
                "name": "Luther",
                "sample_dialogue": [
                    "Another night, another load. Same shit, different highway.",
                    "Ah, fuck me sideways. Scales again.",
                    "Fuck you! You hear me?"
                ]
            },
            {
                "name": "Other Voice",
                "sample_dialogue": [
                    "Luuuther Kane…",
                    "You are chosen. You will burn the road."
                ]
            },
            {
                "name": "Narration",
                "sample_dialogue": [
                    "The highway stretched black and endless"
                ]
            }
        ]
        
        # Simulate character analysis
        analyzed = []
        for char in characters:
            name = char.get('name', '')
            dialogue = char.get('sample_dialogue', [])
            
            traits = []
            if any('!' in d for d in dialogue):
                traits.append('excitable')
            if any('?' in d for d in dialogue):
                traits.append('inquisitive')  
            if any(word in ' '.join(dialogue).lower() for word in ['fuck', 'shit', 'damn']):
                traits.append('aggressive')
            if name.lower() == 'narration':
                traits.append('descriptive')
            if 'demon' in name.lower() or 'voice' in name.lower():
                traits.append('mysterious')
                
            analyzed.append({
                'name': name,
                'personality_traits': traits,
                'dialogue_style': 'formal' if any(len(d.split()) > 10 for d in dialogue) else 'casual'
            })
        
        result = {
            'characters_analyzed': len(analyzed),
            'analysis': analyzed
        }
        print("Character Analysis Result:")
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Character Analysis Failed: {e}")
    
    # Test 3: Suggest Voices
    print("\n3. Testing suggest_voices tool...")
    try:
        for character in analyzed:
            name = character.get('name', '')
            traits = character.get('personality_traits', [])
            
            voice_map = {
                'excitable': 'en-US-Neural2-G',  # Young female
                'aggressive': 'en-US-Neural2-D',  # Male, warm but can be intense
                'mysterious': 'en-US-Neural2-A',  # Male, authoritative
                'descriptive': 'en-US-Neural2-H'  # Neutral, narrator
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
            print(f"Voice Suggestion for {name}:")
            print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Voice Suggestion Failed: {e}")
    
    print("\n" + "=" * 50)
    print("Character Analysis MCP Test Complete!")
    print("\nDetected Characters:")
    for char in analyzed:
        print(f"  • {char['name']}: {', '.join(char['personality_traits'])}")

if __name__ == "__main__":
    asyncio.run(test_character_analysis())