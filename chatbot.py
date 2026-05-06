import os
from openai import OpenAI

class ChatBot:
    def __init__(self):
        """Initialize the ChatBot with OpenAI API"""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-3.5-turbo"
        self.conversation_history = []
        self.system_prompt = """You are an intelligent and helpful AI assistant. 
        You provide clear, accurate, and concise answers to user questions.
        You can help with:
        - Answering questions on various topics
        - Providing explanations
        - Offering advice and suggestions
        - Creative writing
        - Problem-solving
        - And much more!
        
        Always be helpful, respectful, and provide accurate information."""
    
    def get_response(self, user_message):
        """
        Get a response from the ChatBot
        
        Args:
            user_message (str): The user's input message
            
        Returns:
            str: The assistant's response
        """
        try:
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt}
                ] + self.conversation_history,
                max_tokens=500,
                temperature=0.7
            )
            
            # Extract response
            assistant_response = response.choices[0].message.content
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_response
            })
            
            return assistant_response
            
        except Exception as e:
            return f"Error: {str(e)}. Make sure your OPENAI_API_KEY is valid."
    
    def clear_history(self):
        """Clear the conversation history"""
        self.conversation_history = []
    
    def get_history(self):
        """Get the conversation history"""
        return self.conversation_history
