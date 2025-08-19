from typing import List, Dict, Any, Optional
from ocr_processor import MistralOCRProcessor
from vector_store import VectorStore
from mistral_llm import MistralLLM


class RAGSystem:
    """Main RAG system that combines OCR, vector search, and LLM"""
    
    def __init__(self):
        self.ocr_processor = MistralOCRProcessor()
        self.vector_store = VectorStore()
        self.llm = MistralLLM()
        self.pages = []
        self.document_loaded = False
    
    def load_document(self, pdf_path: str) -> bool:
        """Load and process a PDF document"""
        try:
            print("Processing PDF with Mistral OCR...")
            ocr_response = self.ocr_processor.process_pdf(pdf_path)
            
            print("Extracting pages...")
            self.pages = self.ocr_processor.extract_pages(ocr_response)
            
            print("Building vector index...")
            self.vector_store.build_index(self.pages)
            
            self.document_loaded = True
            print(f"Document loaded successfully! {len(self.pages)} pages processed.")
            return True
            
        except Exception as e:
            print(f"Error loading document: {str(e)}")
            return False
    
    def ask_question(self, query: str, top_k: int = 3) -> Dict[str, Any]:
        """Ask a question about the loaded document"""
        if not self.document_loaded:
            return {
                "answer": "No document loaded. Please load a PDF document first.",
                "sources": [],
                "error": "No document loaded"
            }
        
        try:
            # Retrieve relevant chunks
            retrieved_chunks = self.vector_store.search(query, top_k=top_k)
            
            # Generate answer
            answer = self.llm.generate_response(query, retrieved_chunks)
            
            # Format sources
            sources = []
            for chunk in retrieved_chunks:
                sources.append({
                    "page_number": chunk['page_number'],
                    "text": chunk['text'][:200] + "..." if len(chunk['text']) > 200 else chunk['text'],
                    "similarity_score": chunk['score']
                })
            
            return {
                "answer": answer,
                "sources": sources,
                "error": None
            }
            
        except Exception as e:
            return {
                "answer": f"Error processing question: {str(e)}",
                "sources": [],
                "error": str(e)
            }
    
    def get_document_summary(self) -> str:
        """Get a summary of the loaded document"""
        if not self.document_loaded:
            return "No document loaded. Please load a PDF document first."
        
        try:
            return self.llm.summarize_document(self.pages)
        except Exception as e:
            return f"Error generating summary: {str(e)}"
    
    def get_document_info(self) -> Dict[str, Any]:
        """Get basic information about the loaded document"""
        if not self.document_loaded:
            return {"loaded": False}
        
        total_text_length = sum(len(page['plain_text']) for page in self.pages)
        
        return {
            "loaded": True,
            "total_pages": len(self.pages),
            "total_chunks": len(self.vector_store.chunks) if self.vector_store.chunks else 0,
            "total_text_length": total_text_length,
            "embedding_dimension": self.vector_store.dimension
        }
