# AI Agents MCP Server Setup Guide

This guide shows how to configure MCP servers for your AI agents: **Kilo Code**, **AMP**, **Roo Code**, **Zencoder**, **Amazon Q**, **Google Gemini**, and **Cloud Code**.

## Quick Summary

### Existing MCP Servers Ready to Use:

1. **Context7** - Vector database (already configured)
2. **Codegen Platform** - Agent management and workflows
3. **Firebase** - Database and authentication
4. **Google Cloud** - TTS and cloud services
5. **GitHub** - Repository management

### Custom MCP Servers Created:

1. **EtoAudioBook MCP** - Your audiobook workflow (implemented)
2. **TTS Specialist** - Advanced text-to-speech operations
3. **Character Analysis** - Character detection and role assignment
4. **React Development** - Frontend development tools
5. **Flask API** - Backend development tools

## Agent-Specific Configurations

### Kilo Code (Full-stack Development)

```json
{
  "mcpServers": {
    "etoaudiobook": {
      "command": "python",
      "args": ["mcp-servers/etoaudiobook-mcp/server.py"],
      "env": {}
    },
    "context7": {
      "command": "npx",
      "args": ["@upstash/context7-mcp"]
    },
    "react-dev": {
      "command": "python",
      "args": ["mcp-servers/react-dev-mcp/server.py"]
    }
  }
}
```

### AMP (Content Analysis)

```json
{
  "mcpServers": {
    "character-analysis": {
      "command": "python",
      "args": ["mcp-servers/character-analysis-mcp/server.py"]
    },
    "context7": {
      "command": "npx",
      "args": ["@upstash/context7-mcp"]
    },
    "firebase": {
      "command": "npx",
      "args": ["@firebase/mcp-server"]
    }
  }
}
```

### Roo Code (Development Workflow)

```json
{
  "mcpServers": {
    "etoaudiobook": {
      "command": "python",
      "args": ["mcp-servers/etoaudiobook-mcp/server.py"]
    },
    "codegen": {
      "transport": "http",
      "url": "https://mcp.codegen.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_CODEGEN_API_KEY"
      }
    },
    "react-dev": {
      "command": "python",
      "args": ["mcp-servers/react-dev-mcp/server.py"]
    }
  }
}
```

### Zencoder (Backend Processing)

```json
{
  "mcpServers": {
    "character-analysis": {
      "command": "python",
      "args": ["mcp-servers/character-analysis-mcp/server.py"]
    },
    "tts-specialist": {
      "command": "python",
      "args": ["mcp-servers/tts-specialist-mcp/server.py"]
    },
    "flask-api": {
      "command": "python",
      "args": ["mcp-servers/flask-api-mcp/server.py"]
    }
  }
}
```

### Amazon Q (Cloud Analysis)

```json
{
  "mcpServers": {
    "character-analysis": {
      "command": "python",
      "args": ["mcp-servers/character-analysis-mcp/server.py"]
    },
    "google-cloud": {
      "command": "npx",
      "args": ["@google-cloud/mcp-server"]
    },
    "flask-api": {
      "command": "python",
      "args": ["mcp-servers/flask-api-mcp/server.py"]
    }
  }
}
```

### Google Gemini (AI Content Generation)

```json
{
  "mcpServers": {
    "tts-specialist": {
      "command": "python",
      "args": ["mcp-servers/tts-specialist-mcp/server.py"]
    },
    "google-cloud": {
      "command": "npx",
      "args": ["@google-cloud/mcp-server"]
    },
    "flask-api": {
      "command": "python",
      "args": ["mcp-servers/flask-api-mcp/server.py"]
    }
  }
}
```

### Cloud Code (Cloud Development)

```json
{
  "mcpServers": {
    "react-dev": {
      "command": "python",
      "args": ["mcp-servers/react-dev-mcp/server.py"]
    },
    "codegen": {
      "transport": "http",
      "url": "https://mcp.codegen.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_CODEGEN_API_KEY"
      }
    },
    "google-cloud": {
      "command": "npx",
      "args": ["@google-cloud/mcp-server"]
    }
  }
}
```

## Installation Instructions

### 1. Install EtoAudioBook MCP Server (Already Created)

```bash
cd mcp-servers/etoaudiobook-mcp
pip install -r requirements.txt
```

### 2. Test the EtoAudioBook MCP Server

```bash
python server.py
```

### 3. Install Context7 (Already Configured)

```bash
npm install @upstash/context7-mcp
```

### 4. Install Additional MCP Servers

```bash
# Firebase MCP
npm install @firebase/mcp-server

# Google Cloud MCP
npm install @google-cloud/mcp-server

# GitHub MCP
npm install @github/mcp-server
```

## Available Tools by Server

### EtoAudioBook MCP Server

- `detect_characters` - Extract character roles from markdown
- `assign_voices` - Map characters to TTS voices
- `voice_library` - Get available TTS voices
- `manage_chapters` - Handle chapter processing
- `synthesize_audio` - Generate audio synthesis config

### Context7 MCP Server

- `vector_search` - Semantic search in documents
- `store_context` - Store context for retrieval
- `similarity_search` - Find similar content

### Codegen MCP Server

- `create_agent_run` - Create new agent tasks
- `get_agent_status` - Check agent run status
- `list_organizations` - Get organization info

## Usage Examples

### Using EtoAudioBook MCP with Kilo Code

```
Prompt: "Use the detect_characters tool to find all characters in this markdown text: **John:** Hello there! **Mary:** Hi John, how are you?"

Expected Response: The agent will use the EtoAudioBook MCP server to extract characters John and Mary, then suggest appropriate voices for each.
```

### Using Context7 with AMP

```
Prompt: "Store this audiobook chapter in the vector database and find similar content from previous chapters."

Expected Response: The agent will use Context7 to store and search for semantically similar content.
```

## Next Steps

1. **Test the EtoAudioBook MCP server** with your agents
2. **Create the remaining custom MCP servers** based on priority:
   - TTS Specialist (high priority)
   - Character Analysis (medium priority)
   - React Development (medium priority)
   - Flask API (low priority)
3. **Configure each agent** with their recommended MCP servers
4. **Test workflows** to ensure proper integration

## Troubleshooting

### Common Issues:

1. **MCP server not starting**: Check Python/Node.js installation and dependencies
2. **Agent can't find tools**: Verify MCP server configuration in agent settings
3. **Permission errors**: Ensure proper file permissions for MCP server scripts

### Debug Commands:

```bash
# Test EtoAudioBook MCP server
python mcp-servers/etoaudiobook-mcp/server.py

# Test Context7 MCP server
node test_context7.js

# Check MCP server logs
tail -f ~/.mcp/logs/server.log
```

This setup gives each of your AI agents specialized tools for your audiobook generation workflow while leveraging existing MCP servers for common development tasks.
