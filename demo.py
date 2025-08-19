#!/usr/bin/env python3
"""
Demo script showing how to use the RAG system programmatically
"""

from rag_system import RAGSystem
import os

def demo_rag_system():
    """Demonstrate the RAG system functionality"""
    
    print("🚀 RAG System Demo")
    print("=" * 50)
    
    # Initialize RAG system
    print("📚 Initializing RAG System...")
    rag = RAGSystem()
    
    # Check if system is ready
    print(f"✅ System initialized successfully!")
    print(f"📊 System info: {rag.get_document_info()}")
    
    # Example usage (you would load a real PDF here)
    print("\n📄 To use the system:")
    print("1. Load a PDF document:")
    print("   success = rag.load_document('path/to/your/document.pdf')")
    
    print("\n2. Ask questions:")
    print("   result = rag.ask_question('What is this document about?')")
    
    print("\n3. Get document summary:")
    print("   summary = rag.get_document_summary()")
    
    print("\n🌐 Or use the web interface:")
    print("   streamlit run app.py")
    print("   Open: http://localhost:8502")
    
    print("\n📖 For complete documentation, see:")
    print("   - README.md")
    print("   - RAG_SYSTEM_GUIDE.md")

if __name__ == "__main__":
    demo_rag_system()
