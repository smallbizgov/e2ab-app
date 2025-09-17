#!/usr/bin/env python3
"""Test complete audiobook generation workflow"""

import asyncio
import json
import sys
import os
from pathlib import Path

# Add MCP server paths
sys.path.append('mcp-servers/etoaudiobook-mcp')

async def test_audiobook_workflow():
    """Test the complete audiobook generation workflow"""
    
    print("EtoAudioBook Complete Workflow Test")
    print("=" * 50)
    
    # Load the actual manuscript
    manuscript_path = Path("Ebook_Proj/Diesel Demon/Diesel Demon_ Chapter One – Blacktop Baptism.md")
    
    if not manuscript_path.exists():
        print("Manuscript file not found!")
        return
    
    with open(manuscript_path, 'r', encoding='utf-8') as f:
        manuscript_content = f.read()
    
    print(f"Loaded manuscript: {len(manuscript_content)} characters")
    
    try:
        from server import CharacterDetector, VoiceLibrary
        
        # Step 1: Character Detection
        print("\nStep 1: Character Detection")
        print("-" * 30)
        detector = CharacterDetector()
        characters = detector.extract_characters(manuscript_content)
        
        print(f"Detected {len(characters)} characters:")
        for i, char in enumerate(characters, 1):
            print(f"  {i}. {char['name']}")
            print(f"     Lines: {char['dialogue_count']}")
            print(f"     Words: {char['total_words']}")
            if char['sample_dialogue']:
                sample = char['sample_dialogue'][0][:60] + "..." if len(char['sample_dialogue'][0]) > 60 else char['sample_dialogue'][0]
                print(f"     Sample: \"{sample}\"")
            print()
        
        # Step 2: Voice Assignment
        print("Step 2: Voice Assignment")
        print("-" * 30)
        voice_lib = VoiceLibrary()
        voice_assignments = []
        
        for char in characters:
            suggestion = voice_lib.suggest_voice(char['name'], char['sample_dialogue'])
            voice_assignments.append({
                'character': char['name'],
                'voice': suggestion['suggested_voice'],
                'confidence': suggestion['confidence'],
                'category': suggestion['category']
            })
            
            print(f"  {char['name']}:")
            print(f"    Voice: {suggestion['suggested_voice']['name']}")
            print(f"    Description: {suggestion['suggested_voice']['description']}")
            print(f"    Confidence: {suggestion['confidence']}")
            print()
        
        # Step 3: Chapter Analysis
        print("Step 3: Chapter Analysis")
        print("-" * 30)
        
        # Simulate chapter processing
        chapters = [
            {
                'title': 'Chapter One – Blacktop Baptism',
                'content': manuscript_content
            }
        ]
        
        for chapter in chapters:
            word_count = len(chapter['content'].split())
            estimated_duration = word_count / 150  # ~150 words per minute
            
            print(f"  {chapter['title']}:")
            print(f"    Word count: {word_count}")
            print(f"    Estimated duration: {estimated_duration:.1f} minutes")
            print(f"    Characters in chapter: {len(characters)}")
            print()
        
        # Step 4: Audio Synthesis Planning
        print("Step 4: Audio Synthesis Planning")
        print("-" * 30)
        
        total_segments = 0
        total_estimated_time = 0
        
        for char in characters:
            segments = char['dialogue_count']
            avg_words_per_segment = char['total_words'] / segments if segments > 0 else 0
            estimated_time = (char['total_words'] / 150) * 60  # seconds
            
            total_segments += segments
            total_estimated_time += estimated_time
            
            print(f"  {char['name']}:")
            print(f"    Segments to synthesize: {segments}")
            print(f"    Average words per segment: {avg_words_per_segment:.1f}")
            print(f"    Estimated synthesis time: {estimated_time:.1f} seconds")
            print()
        
        # Summary
        print("Workflow Summary")
        print("=" * 50)
        print(f"  Manuscript: Diesel Demon - Chapter One")
        print(f"  Total characters: {len(characters)}")
        print(f"  Total dialogue segments: {total_segments}")
        print(f"  Total estimated audio: {total_estimated_time/60:.1f} minutes")
        print(f"  Voice assignments: {len(voice_assignments)}")
        print()
        
        # Character breakdown
        print("Character Breakdown:")
        for assignment in voice_assignments:
            char_data = next(c for c in characters if c['name'] == assignment['character'])
            print(f"  - {assignment['character']}: {char_data['dialogue_count']} lines -> {assignment['voice']['name']}")
        
        print("\nWorkflow test completed successfully!")
        
    except ImportError as e:
        print(f"Failed to import MCP server: {e}")
    except Exception as e:
        print(f"Workflow test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_audiobook_workflow())