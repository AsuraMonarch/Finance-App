import os
import tempfile
from pypdf import PdfReader
from openai import OpenAI
import re

class PDFQnA:
    def __init__(self):
        """Initialize PDF Q&A with OpenAI API"""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-3.5-turbo"
    
    def extract_text_from_pdf(self, pdf_file):
        """
        Extract text from PDF file
        
        Args:
            pdf_file: Uploaded PDF file from Streamlit
            
        Returns:
            str: Extracted text from PDF
        """
        try:
            # Save uploaded file to temporary location
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(pdf_file.read())
                tmp_path = tmp_file.name
            
            # Read PDF
            pdf_reader = PdfReader(tmp_path)
            text = ""
            
            for page_num, page in enumerate(pdf_reader.pages):
                text += f"\n--- Page {page_num + 1} ---\n"
                text += page.extract_text()
            
            # Clean up temporary file
            os.unlink(tmp_path)
            
            if not text.strip():
                raise ValueError("No text could be extracted from the PDF")
            
            return text
        
        except Exception as e:
            raise Exception(f"Error extracting PDF text: {str(e)}")
    
    def answer_question(self, pdf_content, question):
        """
        Answer a question based on PDF content
        
        Args:
            pdf_content (str): The extracted PDF content
            question (str): The user's question
            
        Returns:
            str: The answer based on PDF content
        """
        try:
            # Truncate content if too long to stay within token limits
            if len(pdf_content) > 8000:
                pdf_content = pdf_content[:8000] + "\n[Content truncated due to length]"
            
            # Create prompt
            prompt = f"""Based on the following PDF content, answer the user's question.
If the answer is not found in the PDF content, say "The information is not available in the provided PDF."

PDF Content:
{pdf_content}

Question: {question}

Answer:"""
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert at answering questions based on document content. Provide accurate, concise answers based only on the provided text."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=500,
                temperature=0.5
            )
            
            answer = response.choices[0].message.content
            return answer
        
        except Exception as e:
            return f"Error answering question: {str(e)}"
    
    def extract_and_process_pdf(self, pdf_file, question):
        """
        Complete workflow: extract PDF and answer question
        
        Args:
            pdf_file: Uploaded PDF file
            question (str): The question to answer
            
        Returns:
            dict: Contains extracted text and answer
        """
        try:
            text = self.extract_text_from_pdf(pdf_file)
            answer = self.answer_question(text, question)
            
            return {
                "success": True,
                "text": text,
                "answer": answer
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
