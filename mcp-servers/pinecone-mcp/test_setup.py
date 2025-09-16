#!/usr/bin/env python3
"""
Test script to verify Pinecone MCP server setup
"""

import os
import asyncio
from pinecone import Pinecone
import openai

def test_environment_variables():
    """Test if required environment variables are set"""
    print("🔍 Checking environment variables...")
    
    pinecone_key = os.getenv("PINECONE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    index_name = os.getenv("PINECONE_INDEX_NAME", "documents")
    
    if not pinecone_key:
        print("❌ PINECONE_API_KEY not set")
        return False
    else:
        print("✅ PINECONE_API_KEY is set")
    
    if not openai_key:
        print("❌ OPENAI_API_KEY not set")
        return False
    else:
        print("✅ OPENAI_API_KEY is set")
    
    print(f"📋 Index name: {index_name}")
    return True

def test_pinecone_connection():
    """Test Pinecone connection and index access"""
    print("\n🔍 Testing Pinecone connection...")
    
    try:
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        
        # List indexes
        indexes = pc.list_indexes()
        print(f"✅ Connected to Pinecone. Available indexes: {[idx.name for idx in indexes]}")
        
        # Check if our index exists
        index_name = os.getenv("PINECONE_INDEX_NAME", "documents")
        index_names = [idx.name for idx in indexes]
        
        if index_name in index_names:
            print(f"✅ Index '{index_name}' found")
            
            # Get index stats
            index = pc.Index(index_name)
            stats = index.describe_index_stats()
            print(f"📊 Index stats: {stats.total_vector_count} vectors, {stats.dimension} dimensions")
            
            return True
        else:
            print(f"❌ Index '{index_name}' not found. Available: {index_names}")
            print(f"💡 Create an index named '{index_name}' in Pinecone Console")
            return False
            
    except Exception as e:
        print(f"❌ Pinecone connection failed: {e}")
        return False

async def test_openai_connection():
    """Test OpenAI connection and embeddings"""
    print("\n🔍 Testing OpenAI connection...")
    
    try:
        client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Test embeddings
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input="This is a test sentence for embeddings."
        )
        
        embedding = response.data[0].embedding
        print(f"✅ OpenAI embeddings working. Dimension: {len(embedding)}")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI connection failed: {e}")
        return False

async def test_full_workflow():
    """Test the complete workflow: add document, search, delete"""
    print("\n🔍 Testing full workflow...")
    
    try:
        # Initialize clients
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        index = pc.Index(os.getenv("PINECONE_INDEX_NAME", "documents"))
        client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Test document
        test_doc_id = "test-doc-001"
        test_text = "This is a test document for the EtoAudioBook MCP server setup."
        test_metadata = {"type": "test", "created_by": "setup_script"}
        
        print("📝 Adding test document...")
        
        # Get embedding
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=test_text
        )
        embedding = response.data[0].embedding
        
        # Add to Pinecone
        index.upsert(vectors=[(test_doc_id, embedding, {**test_metadata, "text": test_text})])
        print("✅ Test document added")
        
        # Wait a moment for indexing
        await asyncio.sleep(2)
        
        print("🔍 Searching for test document...")
        
        # Search
        query_response = client.embeddings.create(
            model="text-embedding-3-small",
            input="test document EtoAudioBook"
        )
        query_embedding = query_response.data[0].embedding
        
        search_results = index.query(
            vector=query_embedding,
            top_k=5,
            include_metadata=True
        )
        
        found_test_doc = False
        for match in search_results.matches:
            if match.id == test_doc_id:
                found_test_doc = True
                print(f"✅ Found test document with score: {match.score:.4f}")
                break
        
        if not found_test_doc:
            print("⚠️ Test document not found in search results")
        
        # Clean up
        print("🧹 Cleaning up test document...")
        index.delete(ids=[test_doc_id])
        print("✅ Test document deleted")
        
        return True
        
    except Exception as e:
        print(f"❌ Full workflow test failed: {e}")
        return False

async def main():
    """Run all tests"""
    print("🚀 Starting Pinecone MCP Server Setup Test\n")
    
    # Test environment variables
    if not test_environment_variables():
        print("\n❌ Environment variables test failed. Please set required variables.")
        return
    
    # Test Pinecone
    if not test_pinecone_connection():
        print("\n❌ Pinecone connection test failed. Please check your setup.")
        return
    
    # Test OpenAI
    if not await test_openai_connection():
        print("\n❌ OpenAI connection test failed. Please check your API key.")
        return
    
    # Test full workflow
    if not await test_full_workflow():
        print("\n❌ Full workflow test failed.")
        return
    
    print("\n🎉 All tests passed! Your Pinecone MCP server is ready to use.")
    print("\n📋 Next steps:")
    print("1. Add the server configuration to your claude_desktop_config.json")
    print("2. Restart Claude Desktop")
    print("3. Start adding documents and searching!")

if __name__ == "__main__":
    asyncio.run(main())
