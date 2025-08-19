import streamlit as st
import os
from pathlib import Path
from rag_system import RAGSystem

# Page config
st.set_page_config(
    page_title="Simple RAG System",
    page_icon="📚",
    layout="wide"
)

# Initialize session state
if 'rag_system' not in st.session_state:
    st.session_state.rag_system = None
if 'document_loaded' not in st.session_state:
    st.session_state.document_loaded = False

def main():
    st.title("📚 Simple RAG System with Mistral AI")
    st.markdown("Upload a PDF document and ask questions about it!")
    
    # Sidebar for document upload and info
    with st.sidebar:
        st.header("📄 Document Upload")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Choose a PDF file",
            type="pdf",
            help="Upload a PDF document to analyze"
        )
        
        if uploaded_file is not None:
            # Save uploaded file temporarily
            temp_path = f"temp_{uploaded_file.name}"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            if st.button("Process Document", type="primary"):
                try:
                    with st.spinner("Processing document with Mistral AI..."):
                        # Initialize RAG system if needed
                        if st.session_state.rag_system is None:
                            st.session_state.rag_system = RAGSystem()
                        
                        # Load document
                        success = st.session_state.rag_system.load_document(temp_path)
                        
                        if success:
                            st.session_state.document_loaded = True
                            st.success("Document processed successfully!")
                        else:
                            st.error("Failed to process document. Check your Mistral API key.")
                
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                
                finally:
                    # Clean up temp file
                    if os.path.exists(temp_path):
                        os.remove(temp_path)
        
        # Document info
        if st.session_state.document_loaded and st.session_state.rag_system:
            st.header("📊 Document Info")
            doc_info = st.session_state.rag_system.get_document_info()
            
            st.metric("Total Pages", doc_info['total_pages'])
            st.metric("Text Chunks", doc_info['total_chunks'])
            st.metric("Text Length", f"{doc_info['total_text_length']:,} chars")
            
            # Document summary
            if st.button("Generate Summary"):
                with st.spinner("Generating summary..."):
                    summary = st.session_state.rag_system.get_document_summary()
                    st.write("**Document Summary:**")
                    st.write(summary)
    
    # Main content area
    if not st.session_state.document_loaded:
        st.info("👈 Please upload and process a PDF document to start asking questions.")
        
        # API key setup instructions
        st.header("🔧 Setup Instructions")
        st.markdown("""
        1. **Get Mistral API Key**: Sign up at [Mistral AI](https://mistral.ai/) and get your API key
        2. **Set Environment Variable**: Create a `.env` file with your API key:
           ```
           MISTRAL_API_KEY=your_api_key_here
           ```
        3. **Install Dependencies**: 
           ```bash
           pip install -r requirements.txt
           ```
        4. **Upload PDF**: Use the sidebar to upload and process your PDF document
        """)
        
    else:
        # Question asking interface
        st.header("🤔 Ask Questions")
        
        # Query input
        query = st.text_input(
            "Ask a question about your document:",
            placeholder="What is this document about?",
            help="Type your question here"
        )
        
        # Search parameters
        col1, col2 = st.columns([3, 1])
        with col2:
            top_k = st.selectbox("Number of sources", [1, 2, 3, 4, 5], index=2)
        
        if st.button("Ask Question", type="primary", disabled=not query):
            if query:
                with st.spinner("Searching and generating answer..."):
                    result = st.session_state.rag_system.ask_question(query, top_k=top_k)
                    
                    if result['error']:
                        st.error(f"Error: {result['error']}")
                    else:
                        # Display answer
                        st.subheader("💡 Answer")
                        st.write(result['answer'])
                        
                        # Display sources
                        if result['sources']:
                            st.subheader("📖 Sources")
                            for i, source in enumerate(result['sources'], 1):
                                with st.expander(f"Source {i} - Page {source['page_number']} (Score: {source['similarity_score']:.3f})"):
                                    st.write(source['text'])
        
        # Sample questions
        st.header("💭 Sample Questions")
        sample_questions = [
            "What is the main purpose of this document?",
            "What are the key objectives?",
            "What are the project outcomes?",
            "Who are the stakeholders mentioned?",
            "What is the timeline or schedule?"
        ]
        
        for question in sample_questions:
            if st.button(question, key=f"sample_{question}"):
                with st.spinner("Searching and generating answer..."):
                    result = st.session_state.rag_system.ask_question(question, top_k=top_k)
                    
                    if result['error']:
                        st.error(f"Error: {result['error']}")
                    else:
                        st.subheader("💡 Answer")
                        st.write(result['answer'])
                        
                        if result['sources']:
                            st.subheader("📖 Sources")
                            for i, source in enumerate(result['sources'], 1):
                                with st.expander(f"Source {i} - Page {source['page_number']}"):
                                    st.write(source['text'])

if __name__ == "__main__":
    main()
