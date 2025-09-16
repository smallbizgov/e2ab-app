#!/usr/bin/env python3
"""
Pinecone MCP Server

A Model Context Protocol server that provides document search and RAG capabilities using Pinecone vector database.
"""

import asyncio
import json
import logging
import os
from typing import Any, Dict, List, Optional, Sequence

import openai
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolRequest,
    CallToolResult,
    ListToolsRequest,
    ListToolsResult,
    TextContent,
    Tool,
)
from pinecone import Pinecone
from pydantic import BaseModel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "documents")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
EMBEDDING_DIMENSION = int(os.getenv("EMBEDDING_DIMENSION", "1536"))

# Initialize clients
pc = None
index = None
openai_client = None

if PINECONE_API_KEY:
    pc = Pinecone(api_key=PINECONE_API_KEY)
    
if OPENAI_API_KEY:
    openai_client = openai.OpenAI(api_key=OPENAI_API_KEY)


class SearchResult(BaseModel):
    """Model for search results"""
    id: str
    score: float
    metadata: Dict[str, Any]
    content: Optional[str] = None


class DocumentChunk(BaseModel):
    """Model for document chunks"""
    text: str
    metadata: Dict[str, Any]


async def get_embedding(text: str) -> List[float]:
    """Get embedding for text using OpenAI"""
    if not openai_client:
        raise ValueError("OpenAI API key not configured")
    
    try:
        response = openai_client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=text
        )
        return response.data[0].embedding
    except Exception as e:
        logger.error(f"Error getting embedding: {e}")
        raise


async def search_documents(query: str, top_k: int = 5, filter_dict: Optional[Dict] = None) -> List[SearchResult]:
    """Search documents in Pinecone index"""
    if not pc or not index:
        raise ValueError("Pinecone not properly configured")
    
    try:
        # Get query embedding
        query_embedding = await get_embedding(query)
        
        # Search in Pinecone
        search_response = index.query(
            vector=query_embedding,
            top_k=top_k,
            include_metadata=True,
            filter=filter_dict
        )
        
        results = []
        for match in search_response.matches:
            result = SearchResult(
                id=match.id,
                score=match.score,
                metadata=match.metadata or {},
                content=match.metadata.get("text", "") if match.metadata else ""
            )
            results.append(result)
        
        return results
    except Exception as e:
        logger.error(f"Error searching documents: {e}")
        raise


async def upsert_document(doc_id: str, text: str, metadata: Optional[Dict] = None) -> bool:
    """Add or update a document in the Pinecone index"""
    if not pc or not index:
        raise ValueError("Pinecone not properly configured")
    
    try:
        # Get text embedding
        embedding = await get_embedding(text)
        
        # Prepare metadata
        doc_metadata = metadata or {}
        doc_metadata["text"] = text
        
        # Upsert to Pinecone
        index.upsert(vectors=[(doc_id, embedding, doc_metadata)])
        
        return True
    except Exception as e:
        logger.error(f"Error upserting document: {e}")
        raise


async def delete_document(doc_id: str) -> bool:
    """Delete a document from the Pinecone index"""
    if not pc or not index:
        raise ValueError("Pinecone not properly configured")
    
    try:
        index.delete(ids=[doc_id])
        return True
    except Exception as e:
        logger.error(f"Error deleting document: {e}")
        raise


# Create the MCP server
server = Server("pinecone-mcp-server")


@server.list_tools()
async def handle_list_tools() -> List[Tool]:
    """List available tools"""
    return [
        Tool(
            name="search_documents",
            description="Search for documents using semantic similarity. Returns relevant documents based on the query.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to find relevant documents"
                    },
                    "top_k": {
                        "type": "integer",
                        "description": "Number of results to return (default: 5)",
                        "default": 5
                    },
                    "filter": {
                        "type": "object",
                        "description": "Optional metadata filter for search results",
                        "default": None
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="add_document",
            description="Add a new document to the vector database for future searches.",
            inputSchema={
                "type": "object",
                "properties": {
                    "doc_id": {
                        "type": "string",
                        "description": "Unique identifier for the document"
                    },
                    "text": {
                        "type": "string",
                        "description": "The document text content"
                    },
                    "metadata": {
                        "type": "object",
                        "description": "Optional metadata for the document",
                        "default": {}
                    }
                },
                "required": ["doc_id", "text"]
            }
        ),
        Tool(
            name="delete_document",
            description="Delete a document from the vector database.",
            inputSchema={
                "type": "object",
                "properties": {
                    "doc_id": {
                        "type": "string",
                        "description": "Unique identifier of the document to delete"
                    }
                },
                "required": ["doc_id"]
            }
        ),
        Tool(
            name="get_index_stats",
            description="Get statistics about the Pinecone index (number of vectors, dimensions, etc.).",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> List[TextContent]:
    """Handle tool calls"""
    try:
        if name == "search_documents":
            query = arguments["query"]
            top_k = arguments.get("top_k", 5)
            filter_dict = arguments.get("filter")
            
            results = await search_documents(query, top_k, filter_dict)
            
            response = {
                "query": query,
                "results": [result.model_dump() for result in results],
                "total_results": len(results)
            }
            
            return [TextContent(
                type="text",
                text=json.dumps(response, indent=2)
            )]
        
        elif name == "add_document":
            doc_id = arguments["doc_id"]
            text = arguments["text"]
            metadata = arguments.get("metadata", {})
            
            success = await upsert_document(doc_id, text, metadata)
            
            response = {
                "success": success,
                "doc_id": doc_id,
                "message": f"Document '{doc_id}' added successfully" if success else "Failed to add document"
            }
            
            return [TextContent(
                type="text",
                text=json.dumps(response, indent=2)
            )]
        
        elif name == "delete_document":
            doc_id = arguments["doc_id"]
            
            success = await delete_document(doc_id)
            
            response = {
                "success": success,
                "doc_id": doc_id,
                "message": f"Document '{doc_id}' deleted successfully" if success else "Failed to delete document"
            }
            
            return [TextContent(
                type="text",
                text=json.dumps(response, indent=2)
            )]
        
        elif name == "get_index_stats":
            if not index:
                raise ValueError("Pinecone index not configured")
            
            stats = index.describe_index_stats()
            
            response = {
                "total_vector_count": stats.total_vector_count,
                "dimension": stats.dimension,
                "index_fullness": stats.index_fullness,
                "namespaces": dict(stats.namespaces) if stats.namespaces else {}
            }
            
            return [TextContent(
                type="text",
                text=json.dumps(response, indent=2)
            )]
        
        else:
            raise ValueError(f"Unknown tool: {name}")
    
    except Exception as e:
        logger.error(f"Error in tool call {name}: {e}")
        return [TextContent(
            type="text",
            text=json.dumps({"error": str(e)}, indent=2)
        )]


async def main():
    """Main function to run the server"""
    global index
    
    # Initialize Pinecone index if configured
    if pc and PINECONE_INDEX_NAME:
        try:
            index = pc.Index(PINECONE_INDEX_NAME)
            logger.info(f"Connected to Pinecone index: {PINECONE_INDEX_NAME}")
        except Exception as e:
            logger.error(f"Failed to connect to Pinecone index: {e}")
    
    # Run the server
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="pinecone-mcp-server",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=None,
                    experimental_capabilities=None,
                ),
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())