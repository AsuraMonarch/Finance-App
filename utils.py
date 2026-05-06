"""
Utility functions for AI Assistant App
"""

import re
import time
from functools import wraps

def sanitize_text(text):
    """
    Sanitize text input
    
    Args:
        text (str): Input text
        
    Returns:
        str: Sanitized text
    """
    # Remove extra whitespace
    text = " ".join(text.split())
    # Remove special characters that might cause issues
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    return text.strip()

def truncate_text(text, max_length=512):
    """
    Truncate text to maximum length
    
    Args:
        text (str): Input text
        max_length (int): Maximum length
        
    Returns:
        str: Truncated text
    """
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text

def count_tokens_approximate(text):
    """
    Approximate token count for OpenAI models
    (Rough estimate: 1 token ≈ 4 characters)
    
    Args:
        text (str): Input text
        
    Returns:
        int: Approximate token count
    """
    return len(text) // 4

def timer(func):
    """
    Decorator to measure function execution time
    
    Args:
        func: Function to time
        
    Returns:
        Function wrapper
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.2f} seconds")
        return result
    return wrapper

def validate_api_key(api_key):
    """
    Validate OpenAI API key format
    
    Args:
        api_key (str): API key to validate
        
    Returns:
        bool: True if valid format, False otherwise
    """
    if not api_key:
        return False
    
    # OpenAI keys typically start with 'sk-'
    if not api_key.startswith('sk-'):
        return False
    
    # Should be reasonably long
    if len(api_key) < 20:
        return False
    
    return True

def format_response(text):
    """
    Format response text for better readability
    
    Args:
        text (str): Text to format
        
    Returns:
        str: Formatted text
    """
    # Ensure proper spacing after punctuation
    text = re.sub(r'([.!?])\s+', r'\1 ', text)
    # Ensure line breaks are clean
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def extract_keywords(text, num_keywords=5):
    """
    Extract basic keywords from text
    
    Args:
        text (str): Input text
        num_keywords (int): Number of keywords to extract
        
    Returns:
        list: List of keywords
    """
    from sklearn.feature_extraction.text import TfidfVectorizer
    
    try:
        # Split text into sentences
        sentences = text.split('.')
        
        vectorizer = TfidfVectorizer(max_features=num_keywords, stop_words='english')
        vectorizer.fit(sentences)
        
        keywords = vectorizer.get_feature_names_out()
        return list(keywords)
    except:
        # Fallback: return first num_keywords words of length > 4
        words = [w for w in text.split() if len(w) > 4]
        return words[:num_keywords]

def chunk_text(text, chunk_size=1000, overlap=100):
    """
    Split text into overlapping chunks
    
    Args:
        text (str): Text to chunk
        chunk_size (int): Size of each chunk
        overlap (int): Overlap between chunks
        
    Returns:
        list: List of text chunks
    """
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    
    return chunks

def estimate_reading_time(text):
    """
    Estimate reading time in minutes
    
    Args:
        text (str): Text to estimate
        
    Returns:
        float: Estimated reading time in minutes
    """
    word_count = len(text.split())
    reading_speed = 200  # words per minute
    return word_count / reading_speed

def get_summary_stats(text):
    """
    Get statistics about the text
    
    Args:
        text (str): Input text
        
    Returns:
        dict: Statistics dictionary
    """
    words = text.split()
    sentences = text.split('.')
    
    return {
        "character_count": len(text),
        "word_count": len(words),
        "sentence_count": len([s for s in sentences if s.strip()]),
        "average_word_length": sum(len(w) for w in words) / len(words) if words else 0,
        "reading_time_minutes": estimate_reading_time(text)
    }

def safe_get(dictionary, key, default=None):
    """
    Safely get dictionary value
    
    Args:
        dictionary (dict): Dictionary to access
        key: Key to look for
        default: Default value if not found
        
    Returns:
        Value or default
    """
    try:
        return dictionary.get(key, default)
    except:
        return default

@timer
def performance_test(text_size=1000):
    """
    Test performance with sample text
    
    Args:
        text_size (int): Size of test text
        
    Returns:
        dict: Performance results
    """
    import string
    sample_text = " ".join([string.ascii_letters[i % 52] for i in range(text_size)])
    
    stats = get_summary_stats(sample_text)
    tokens = count_tokens_approximate(sample_text)
    
    return {
        "text_size": text_size,
        "stats": stats,
        "tokens": tokens
    }

if __name__ == "__main__":
    # Test utilities
    test_text = "This is a test sentence. It contains multiple words and punctuation marks!"
    
    print("Text Statistics:")
    print(get_summary_stats(test_text))
    
    print("\nApproximate Tokens:")
    print(count_tokens_approximate(test_text))
    
    print("\nReading Time:")
    print(f"{estimate_reading_time(test_text):.2f} minutes")
