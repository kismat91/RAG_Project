import os
import json
import re
from pathlib import Path
from typing import List, Dict, Any
from mistralai import Mistral
from mistralai.models import DocumentURLChunk
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class MistralOCRProcessor:
    """Handles PDF processing using Mistral AI OCR service"""
    
    def __init__(self):
        self.api_key = os.getenv('MISTRAL_API_KEY')
        if not self.api_key:
            raise ValueError("MISTRAL_API_KEY not found in environment variables")
        self.client = Mistral(api_key=self.api_key)
    
    def process_pdf(self, pdf_path: str) -> Dict[str, Any]:
        """Process PDF file using Mistral OCR"""
        try:
            pdf_file = Path(pdf_path)
            if not pdf_file.is_file():
                raise FileNotFoundError(f"PDF file not found: {pdf_path}")
            
            # Upload PDF file to Mistral's OCR service
            uploaded_file = self.client.files.upload(
                file={
                    "file_name": pdf_file.stem,
                    "content": pdf_file.read_bytes(),
                },
                purpose="ocr",
            )
            
            # Get URL for the uploaded file
            signed_url = self.client.files.get_signed_url(file_id=uploaded_file.id, expiry=1)
            
            # Process PDF with OCR
            pdf_response = self.client.ocr.process(
                document=DocumentURLChunk(document_url=signed_url.url),
                model="mistral-ocr-latest",
                include_image_base64=True
            )
            
            # Convert response to dictionary
            response_dict = json.loads(pdf_response.model_dump_json())
            return response_dict
            
        except Exception as e:
            raise Exception(f"Error processing PDF: {str(e)}")
    
    def clean_plain_text(self, markdown_str: str) -> str:
        """Clean markdown string to plain text for embeddings"""
        # Remove markdown images
        text = re.sub(r'!\[.*?\]\(.*?\)', '', markdown_str)
        
        # Replace HTML tags like <br> with newlines
        text = re.sub(r'<br\s*/?>', '\n', text)
        
        # Remove markdown special characters
        text = re.sub(r'[#>*_\-\|`]', '', text)
        
        # Remove markdown links
        text = re.sub(r'\[.*?\]\(.*?\)', '', text)
        
        # Remove LaTeX math ($...$)
        text = re.sub(r'\$.*?\$', '', text)
        
        # Normalize whitespace and newlines
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'\n\s*\n', '\n', text)
        text = text.strip()
        
        return text
    
    def extract_pages(self, ocr_response: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract structured page data from OCR response"""
        structured_pages = []
        
        if 'pages' in ocr_response:
            for page in ocr_response['pages']:
                # Extract markdown directly
                page_markdown = page.get('markdown', '').strip()
                
                # Generate clean plain text for embeddings
                page_plain_text = self.clean_plain_text(page_markdown)
                
                structured_page = {
                    "page_number": page.get('index', 0),
                    "markdown": page_markdown,
                    "plain_text": page_plain_text
                }
                
                structured_pages.append(structured_page)
        
        return structured_pages
