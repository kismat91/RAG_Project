#!/usr/bin/env python3
"""
Simple test script to verify the RAG system setup
"""

import os
from dotenv import load_dotenv

def test_environment():
    """Test environment setup"""
    print("🧪 Testing Environment Setup...")
    
    # Load environment variables
    load_dotenv()
    
    # Check API key
    api_key = os.getenv('MISTRAL_API_KEY')
    if api_key:
        print("✅ Mistral API key found")
    else:
        print("❌ Mistral API key not found. Please check your .env file")
        return False
    
    return True

def test_imports():
    """Test if all required packages are installed"""
    print("\n📦 Testing Package Imports...")
    
    try:
        import mistralai
        print("✅ mistralai imported successfully")
    except ImportError:
        print("❌ mistralai not found. Run: pip install mistralai")
        return False
    
    try:
        import sentence_transformers
        print("✅ sentence-transformers imported successfully")
    except ImportError:
        print("❌ sentence-transformers not found. Run: pip install sentence-transformers")
        return False
    
    try:
        import faiss
        print("✅ faiss imported successfully")
    except ImportError:
        print("❌ faiss not found. Run: pip install faiss-cpu")
        return False
    
    try:
        import streamlit
        print("✅ streamlit imported successfully")
    except ImportError:
        print("❌ streamlit not found. Run: pip install streamlit")
        return False
    
    return True

def test_mistral_connection():
    """Test connection to Mistral API"""
    print("\n🔗 Testing Mistral API Connection...")
    
    try:
        from mistralai import Mistral
        
        api_key = os.getenv('MISTRAL_API_KEY')
        if not api_key:
            print("❌ No API key available for testing")
            return False
        
        client = Mistral(api_key=api_key)
        
        # Simple test call
        response = client.chat.complete(
            model="mistral-small-latest",
            messages=[{"role": "user", "content": "Hello, just testing the connection."}],
            max_tokens=10
        )
        
        if response.choices:
            print("✅ Mistral API connection successful")
            return True
        else:
            print("❌ Unexpected response from Mistral API")
            return False
            
    except Exception as e:
        print(f"❌ Mistral API connection failed: {str(e)}")
        return False

def test_rag_components():
    """Test RAG system components"""
    print("\n🧩 Testing RAG Components...")
    
    try:
        from ocr_processor import MistralOCRProcessor
        print("✅ OCR processor can be imported")
    except Exception as e:
        print(f"❌ OCR processor import failed: {str(e)}")
        return False
    
    try:
        from vector_store import VectorStore
        vs = VectorStore()
        print("✅ Vector store initialized successfully")
    except Exception as e:
        print(f"❌ Vector store initialization failed: {str(e)}")
        return False
    
    try:
        from mistral_llm import MistralLLM
        print("✅ Mistral LLM can be imported")
    except Exception as e:
        print(f"❌ Mistral LLM import failed: {str(e)}")
        return False
    
    try:
        from rag_system import RAGSystem
        print("✅ RAG system can be imported")
    except Exception as e:
        print(f"❌ RAG system import failed: {str(e)}")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🚀 Starting RAG System Tests...\n")
    
    tests = [
        test_environment,
        test_imports,
        test_mistral_connection,
        test_rag_components
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {str(e)}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your RAG system is ready to use.")
        print("\n🚀 To start the application, run:")
        print("   streamlit run app.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n📖 For help, check the README.md file")

if __name__ == "__main__":
    main()
