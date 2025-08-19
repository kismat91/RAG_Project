import numpy as np
import faiss
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer


class VectorStore:
    """Handles vector embeddings and similarity search using sentence-transformers"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize with a sentence transformer model"""
        self.embedding_model = SentenceTransformer(model_name)
        self.dimension = self.embedding_model.get_sentence_embedding_dimension()
        self.index = None
        self.documents = []
        self.chunks = []
    
    def create_chunks(self, pages: List[Dict[str, Any]], chunk_size: int = 1000, chunk_overlap: int = 100) -> List[Dict[str, Any]]:
        """Split pages into smaller chunks for better retrieval"""
        chunks = []
        
        for page in pages:
            text = page['plain_text']
            page_number = page['page_number']
            
            # Simple chunking by character count
            start = 0
            while start < len(text):
                end = start + chunk_size
                chunk_text = text[start:end]
                
                # Try to break at sentence boundary
                if end < len(text):
                    last_period = chunk_text.rfind('.')
                    last_newline = chunk_text.rfind('\n')
                    break_point = max(last_period, last_newline)
                    if break_point > start + chunk_size // 2:
                        end = break_point + 1
                        chunk_text = text[start:end]
                
                if chunk_text.strip():
                    chunks.append({
                        'text': chunk_text.strip(),
                        'page_number': page_number,
                        'start_pos': start,
                        'end_pos': end
                    })
                
                start = end - chunk_overlap
        
        return chunks
    
    def build_index(self, pages: List[Dict[str, Any]], chunk_size: int = 1000, chunk_overlap: int = 100):
        """Build FAISS index from pages"""
        # Create chunks
        self.chunks = self.create_chunks(pages, chunk_size, chunk_overlap)
        
        # Extract texts for embedding
        texts = [chunk['text'] for chunk in self.chunks]
        
        # Generate embeddings
        embeddings = self.embedding_model.encode(texts, convert_to_numpy=True)
        
        # Create FAISS index
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings.astype('float32'))
        
        print(f"Built FAISS index with {len(self.chunks)} chunks")
    
    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Search for similar chunks"""
        if self.index is None:
            raise ValueError("Index not built. Call build_index() first.")
        
        # Encode query
        query_embedding = self.embedding_model.encode([query], convert_to_numpy=True)
        
        # Search
        scores, indices = self.index.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.chunks):
                chunk = self.chunks[idx]
                results.append({
                    'text': chunk['text'],
                    'page_number': chunk['page_number'],
                    'score': float(score),
                    'chunk_info': chunk
                })
        
        return results
