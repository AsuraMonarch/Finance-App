"""
Configuration settings for AI Assistant App
"""

# Streamlit Configuration
STREAMLIT_CONFIG = {
    "page_title": "AI Assistant App",
    "page_icon": "🤖",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# OpenAI Configuration
OPENAI_CONFIG = {
    "model_chatbot": "gpt-3.5-turbo",
    "model_pdf_qa": "gpt-3.5-turbo",
    "max_tokens_chatbot": 500,
    "max_tokens_qa": 500,
    "temperature_chatbot": 0.7,
    "temperature_qa": 0.5
}

# Hugging Face Models
HUGGINGFACE_MODELS = {
    "sentiment": "distilbert-base-uncased-finetuned-sst-2-english",
    "summarizer": "facebook/bart-large-cnn"
}

# Text Processing
TEXT_CONFIG = {
    "max_sentiment_length": 500,
    "min_summary_length": 50,
    "max_summary_length": 500,
    "summary_min_length": 10,
    "pdf_max_tokens": 8000,
    "chunk_size": 1024
}

# Model Performance Settings
MODEL_CONFIG = {
    "use_gpu": True,  # Set to False if GPU not available
    "batch_processing": True,
    "cache_models": True
}

# System Prompts
SYSTEM_PROMPTS = {
    "chatbot": """You are an intelligent and helpful AI assistant. 
    You provide clear, accurate, and concise answers to user questions.
    You can help with:
    - Answering questions on various topics
    - Providing explanations
    - Offering advice and suggestions
    - Creative writing
    - Problem-solving
    - And much more!
    
    Always be helpful, respectful, and provide accurate information.""",
    
    "pdf_qa": """You are an expert at answering questions based on document content. 
    Provide accurate, concise answers based only on the provided text.
    If the answer is not found in the document, say "The information is not available in the provided document.\""""
}

# Feature Flags
FEATURES = {
    "chatbot": True,
    "sentiment_analyzer": True,
    "text_summarizer": True,
    "pdf_qa": True
}

# UI Configuration
UI_CONFIG = {
    "max_chat_history": 100,
    "default_summary_length": 150,
    "show_processing_time": True,
    "enable_download": True
}
