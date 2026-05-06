from transformers import pipeline
import warnings
warnings.filterwarnings('ignore')

class TextSummarizer:
    def __init__(self):
        """Initialize the Text Summarizer using Hugging Face transformers"""
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn"
        )
    
    def summarize(self, text, max_length=150, min_length=50):
        """
        Summarize the given text
        
        Args:
            text (str): The text to summarize
            max_length (int): Maximum length of the summary in tokens
            min_length (int): Minimum length of the summary in tokens
            
        Returns:
            str: The summarized text
        """
        try:
            # Check if text is long enough to summarize
            words = text.split()
            if len(words) < 50:
                return "Text is too short to summarize. Please provide more content."
            
            # Truncate text if too long (BART has a max input length)
            if len(text) > 1024:
                text = text[:1024]
            
            # Generate summary
            summary = self.summarizer(
                text,
                max_length=max_length,
                min_length=min_length,
                do_sample=False
            )
            
            return summary[0]['summary_text']
        
        except Exception as e:
            return f"Error during summarization: {str(e)}"
    
    def summarize_long_text(self, text, chunk_size=1024):
        """
        Summarize long text by breaking it into chunks
        
        Args:
            text (str): The long text to summarize
            chunk_size (int): Size of each chunk in characters
            
        Returns:
            str: The summarized text
        """
        try:
            words = text.split()
            
            # If text is not too long, summarize directly
            if len(text) <= chunk_size:
                return self.summarize(text)
            
            # Break text into chunks
            chunks = []
            current_chunk = ""
            
            for word in words:
                if len(current_chunk) + len(word) + 1 <= chunk_size:
                    current_chunk += word + " "
                else:
                    if current_chunk:
                        chunks.append(current_chunk)
                    current_chunk = word + " "
            
            if current_chunk:
                chunks.append(current_chunk)
            
            # Summarize each chunk
            chunk_summaries = []
            for chunk in chunks:
                summary = self.summarize(chunk, max_length=100, min_length=30)
                if not summary.startswith("Error") and not summary.startswith("Text is too short"):
                    chunk_summaries.append(summary)
            
            # Combine chunk summaries
            combined_text = " ".join(chunk_summaries)
            
            # Final summary of all summaries
            return self.summarize(combined_text, max_length=150, min_length=50)
        
        except Exception as e:
            return f"Error during summarization: {str(e)}"
