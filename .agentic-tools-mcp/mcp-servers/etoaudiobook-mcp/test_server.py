import json
import os
import sys
import unittest
from typing import Any, Dict, List

# Ensure we can import the server tools from this directory
CURRENT_DIR = os.path.dirname(__file__)
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

# Import the async tool functions directly
from server import (
    detect_characters,
    assign_voices,
    voice_library,
    manage_chapters,
    synthesize_audio,
)


class TestEtoAudioBookMCPServer(unittest.IsolatedAsyncioTestCase):
    """Unit tests for the EtoAudioBook MCP Server tool functions (direct call)

    We call the async tool functions directly instead of speaking MCP over stdio.
    This avoids protocol framing issues and tests the business logic outputs.
    """

    async def test_detect_characters(self):
        """Test the detect_characters tool"""
        text = "**Narrator:** Once upon a time.\n**Princess:** Oh, no!"
        contents = await detect_characters({"text": text})
        self.assertIsInstance(contents, list)
        self.assertGreater(len(contents), 0)

        result = json.loads(contents[0].text)
        self.assertEqual(result["characters_found"], 2)
        character_names = [c["name"] for c in result["characters"]]
        self.assertIn("Narrator", character_names)
        self.assertIn("Princess", character_names)

    async def test_assign_voices(self):
        """Test the assign_voices tool"""
        characters = [
            {"name": "King Arthur", "sample_dialogue": ["I am the King!"]},
            {"name": "Queen Guinevere", "sample_dialogue": ["Indeed."]},
        ]
        contents = await assign_voices({"characters": characters})
        self.assertIsInstance(contents, list)
        self.assertGreater(len(contents), 0)

        result = json.loads(contents[0].text)
        self.assertEqual(result["total_assignments"], 2)
        assignment_chars = [a["character"] for a in result["voice_assignments"]]
        self.assertIn("King Arthur", assignment_chars)
        self.assertIn("Queen Guinevere", assignment_chars)

    async def test_voice_library(self):
        """Test the voice_library tool"""
        contents = await voice_library({})
        self.assertIsInstance(contents, list)
        self.assertGreater(len(contents), 0)

        result = json.loads(contents[0].text)
        self.assertGreater(result["total_voices"], 0)
        self.assertIn("male", result["available_voices"]) 
        self.assertIn("female", result["available_voices"]) 

    async def test_manage_chapters_analyze(self):
        """Test the manage_chapters tool with the analyze operation"""
        chapters = [
            {"title": "Chapter 1", "content": "Once upon a time..."},
            {"title": "Chapter 2", "content": "The story continues..."},
        ]
        contents = await manage_chapters({"operation": "analyze", "chapters": chapters})
        self.assertIsInstance(contents, list)
        self.assertGreater(len(contents), 0)

        result = json.loads(contents[0].text)
        self.assertEqual(result["total_chapters"], 2)
        self.assertEqual(len(result["chapters_analyzed"]), 2)
        self.assertEqual(result["chapters_analyzed"][0]["title"], "Chapter 1")

    async def test_synthesize_audio(self):
        """Test the synthesize_audio tool"""
        text = "This is a test of the audio synthesis."
        contents = await synthesize_audio({"text": text})
        self.assertIsInstance(contents, list)
        self.assertGreater(len(contents), 0)

        result = json.loads(contents[0].text)
        self.assertEqual(result["text"], text)
        self.assertIn("audio_config", result)


if __name__ == "__main__":
    unittest.main() 
