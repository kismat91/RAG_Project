# Simple RAG System with Mistral AI

A simple Retrieval-Augmented Generation (RAG) system that uses Mistral AI for OCR, embeddings, and text generation. No OpenAI dependency!

## Features

- 📄 **PDF Processing**: Extract text from PDFs using Mistral AI OCR
- 🔍 **Semantic Search**: Find relevant information using sentence transformers
- 🤖 **Question Answering**: Get answers based on document content using Mistral LLM
- 🖥️ **Simple UI**: Easy-to-use Streamlit interface
- 🚫 **No OpenAI**: Uses only Mistral AI and open-source models

## Setup

1. **Clone and navigate to project:**
   ```bash
   cd "Simple RAG Project"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your Mistral API key:
   ```
   MISTRAL_API_KEY=your_mistral_api_key_here
   ```

4. **Get Mistral API Key:**
   - Sign up at [Mistral AI](https://mistral.ai/)
   - Get your API key from the dashboard
   - Add it to your `.env` file

## Usage

1. **Run the application:**
   ```bash
   streamlit run app.py
   ```

2. **Upload a PDF:**
   - Use the sidebar to upload your PDF document
   - Click "Process Document" to extract text using Mistral OCR

3. **Ask Questions:**
   - Type questions about your document
   - Get AI-generated answers with source references
   - Try the sample questions for quick start

## Architecture

- **OCR Processing** (`ocr_processor.py`): Handles PDF text extraction using Mistral AI
- **Vector Store** (`vector_store.py`): Creates embeddings using sentence-transformers and FAISS search
- **LLM Integration** (`mistral_llm.py`): Generates answers using Mistral AI language models
- **RAG System** (`rag_system.py`): Orchestrates the entire RAG pipeline
- **UI** (`app.py`): Streamlit-based user interface

## Models Used

- **OCR**: `mistral-ocr-latest` for PDF text extraction
- **Embeddings**: `all-MiniLM-L6-v2` (sentence-transformers)
- **LLM**: `mistral-large-latest` for question answering
- **Vector Search**: FAISS for similarity search

## Example Questions

- "What is the main purpose of this document?"
- "What are the key objectives?"
- "What are the project outcomes?"
- "Who are the stakeholders mentioned?"
- "What is the timeline or schedule?"

## Troubleshooting

1. **API Key Issues**: Make sure your Mistral API key is correctly set in the `.env` file
2. **PDF Processing**: Ensure your PDF is not password-protected
3. **Memory Issues**: For large documents, consider reducing chunk size in `vector_store.py`

## License

MIT License - feel free to use and modify!
