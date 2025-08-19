# Configuration for RAG System

# Mistral AI Models
MISTRAL_OCR_MODEL = "mistral-ocr-latest"
MISTRAL_LLM_MODEL = "mistral-large-latest"

# Embedding Model (Sentence Transformers)
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
# Alternative models you can try:
# "all-mpnet-base-v2"  # Better quality, slower
# "all-MiniLM-L12-v2"  # Medium quality and speed

# Text Chunking Parameters
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100

# Search Parameters
DEFAULT_TOP_K = 3
MAX_TOP_K = 10

# LLM Parameters
LLM_TEMPERATURE = 0.3
MAX_TOKENS = 500

# UI Configuration
PAGE_TITLE = "Simple RAG System"
PAGE_ICON = "📚"
SIDEBAR_TITLE = "📄 Document Upload"

# File Upload
MAX_FILE_SIZE_MB = 50
ALLOWED_FILE_TYPES = ["pdf"]
