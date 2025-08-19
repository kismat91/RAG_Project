import os
from typing import List, Dict, Any
from mistralai import Mistral
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class MistralLLM:
    """Handles text generation using Mistral AI"""
    
    def __init__(self, model: str = "mistral-large-latest"):
        self.api_key = os.getenv('MISTRAL_API_KEY')
        if not self.api_key:
            raise ValueError("MISTRAL_API_KEY not found in environment variables")
        self.client = Mistral(api_key=self.api_key)
        self.model = model
    
    def generate_response(self, query: str, context_chunks: List[Dict[str, Any]]) -> str:
        """Generate response based on query and retrieved context"""
        
        # Format context from retrieved chunks
        context_text = ""
        for i, chunk in enumerate(context_chunks, 1):
            context_text += f"Context {i} (Page {chunk['page_number']}):\n{chunk['text']}\n\n"
        
        # Create prompt
        prompt = f"""You are an AI assistant that answers questions based on the provided context from a document.

Context:
{context_text}

Question: {query}

Instructions:
- Answer the question based only on the provided context
- If the answer is not in the context, say "I cannot find the answer in the provided context"
- Include page references when possible
- Be concise and accurate

Answer:"""

        try:
            # Generate response using Mistral
            response = self.client.chat.complete(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def summarize_document(self, pages: List[Dict[str, Any]], max_pages: int = 5) -> str:
        """Generate a summary of the document"""
        
        # Take first few pages for summary
        summary_text = ""
        for page in pages[:max_pages]:
            summary_text += f"Page {page['page_number']}:\n{page['plain_text'][:1000]}...\n\n"
        
        prompt = f"""Please provide a concise summary of this document based on the following content:

{summary_text}

Provide a summary that covers:
1. Main topic/purpose
2. Key points
3. Important sections

Summary:"""

        try:
            response = self.client.chat.complete(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=300
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"Error generating summary: {str(e)}"
