# Pinecone MCP Server

A Model Context Protocol (MCP) server that provides document search and RAG (Retrieval Augmented Generation) capabilities using Pinecone vector database and OpenAI embeddings.

## Features

- **Semantic Document Search**: Search through documents using natural language queries
- **Document Management**: Add, update, and delete documents in your vector database
- **Metadata Filtering**: Filter search results based on document metadata
- **Index Statistics**: Get information about your Pinecone index

## Prerequisites

1. **Pinecone Account**: Sign up at [Pinecone](https://www.pinecone.io/) (free tier available)
2. **OpenAI Account**: Sign up at [OpenAI](https://platform.openai.com/) for embeddings API

## Setup Instructions

### 1. Get API Keys

#### Pinecone API Key:
1. Go to [Pinecone Console](https://app.pinecone.io/)
2. Create a new project or select existing one
3. Go to "API Keys" section
4. Copy your API key

#### OpenAI API Key:
1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create a new API key
3. Copy the key

### 2. Create Pinecone Index

1. In Pinecone Console, click "Create Index"
2. Set the following:
   - **Name**: `documents` (or your preferred name)
   - **Dimensions**: `1536` (for OpenAI text-embedding-3-small)
   - **Metric**: `cosine`
   - **Cloud**: Choose your preferred region

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file or set environment variables:

```bash
# Required
PINECONE_API_KEY=your_pinecone_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Optional (with defaults)
PINECONE_INDEX_NAME=documents
EMBEDDING_MODEL=text-embedding-3-small
EMBEDDING_DIMENSION=1536
```

### 5. Test the Server

```bash
python server.py
```

## Claude Desktop Integration

Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "pinecone-mcp-server": {
      "command": "python",
      "args": ["c:\\Users\\Clay\\source\\repos\\EtoAudioBook-App\\mcp-servers\\pinecone-mcp\\server.py"],
      "env": {
        "PINECONE_API_KEY": "your_pinecone_api_key_here",
        "OPENAI_API_KEY": "your_openai_api_key_here",
        "PINECONE_INDEX_NAME": "documents",
        "EMBEDDING_MODEL": "text-embedding-3-small",
        "EMBEDDING_DIMENSION": "1536"
      }
    }
  }
}
```

## Available Tools

### 1. search_documents
Search for documents using semantic similarity.

**Parameters:**
- `query` (required): The search query
- `top_k` (optional): Number of results to return (default: 5)
- `filter` (optional): Metadata filter object

**Example:**
```json
{
  "query": "How to implement authentication?",
  "top_k": 3,
  "filter": {"category": "tutorial"}
}
```

### 2. add_document
Add a new document to the vector database.

**Parameters:**
- `doc_id` (required): Unique identifier for the document
- `text` (required): The document content
- `metadata` (optional): Additional metadata

**Example:**
```json
{
  "doc_id": "auth-guide-001",
  "text": "Authentication is the process of verifying user identity...",
  "metadata": {
    "title": "Authentication Guide",
    "category": "tutorial",
    "author": "John Doe"
  }
}
```

### 3. delete_document
Delete a document from the vector database.

**Parameters:**
- `doc_id` (required): ID of the document to delete

### 4. get_index_stats
Get statistics about your Pinecone index.

**Returns:**
- Total vector count
- Index dimensions
- Index fullness
- Namespace information

## Usage Examples

### Adding Documents
```python
# Add a document about your EtoAudioBook app
{
  "doc_id": "eto-overview",
  "text": "EtoAudioBook is an application that converts ebooks into audiobooks using AI voice synthesis...",
  "metadata": {
    "type": "documentation",
    "project": "EtoAudioBook",
    "section": "overview"
  }
}
```

### Searching Documents
```python
# Search for information about voice synthesis
{
  "query": "How does voice synthesis work in the app?",
  "top_k": 5
}
```

## Troubleshooting

### Common Issues

1. **"Pinecone not properly configured"**
   - Check your PINECONE_API_KEY environment variable
   - Verify your index name exists in Pinecone Console

2. **"OpenAI API key not configured"**
   - Check your OPENAI_API_KEY environment variable
   - Ensure you have credits in your OpenAI account

3. **Dimension mismatch errors**
   - Ensure your Pinecone index dimensions match EMBEDDING_DIMENSION
   - Default is 1536 for text-embedding-3-small

### Index Management

- **View your data**: Use Pinecone Console to browse vectors
- **Reset index**: Delete and recreate if needed
- **Monitor usage**: Check your Pinecone dashboard for usage stats

## Cost Considerations

- **Pinecone**: Free tier includes 1 index with 100K vectors
- **OpenAI**: Embeddings cost ~$0.0001 per 1K tokens
- **Storage**: Each document uses one vector slot in Pinecone

## Security Notes

- Never commit API keys to version control
- Use environment variables or secure secret management
- Consider using Pinecone's metadata filtering for access control