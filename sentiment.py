from transformers import pipeline
import warnings
warnings.filterwarnings('ignore')

class SentimentAnalyzer:
    def __init__(self):
        """Initialize the Sentiment Analyzer using Hugging Face transformers"""
        self.sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
    
    def analyze(self, text):
        """
        Analyze the sentiment of the given text
        
        Args:
            text (str): The text to analyze
            
        Returns:
            dict: Contains sentiment label, confidence score, and detailed scores
        """
        try:
            # Truncate text if too long (max 512 tokens for DistilBERT)
            if len(text) > 500:
                text = text[:500]
            
            # Get sentiment from pipeline
            result = self.sentiment_pipeline(text)[0]
            
            sentiment_label = result['label']
            confidence = result['score']
            
            # Map label to readable format
            sentiment_map = {
                'POSITIVE': 'Positive',
                'NEGATIVE': 'Negative'
            }
            
            readable_sentiment = sentiment_map.get(sentiment_label, sentiment_label)
            
            return {
                "sentiment": readable_sentiment,
                "confidence": confidence,
                "score": confidence if readable_sentiment == 'Positive' else -confidence,
                "scores": {
                    "Positive": confidence if readable_sentiment == 'Positive' else 1 - confidence,
                    "Negative": 1 - confidence if readable_sentiment == 'Positive' else confidence
                }
            }
        
        except Exception as e:
            return {
                "sentiment": "Error",
                "confidence": 0.0,
                "score": 0.0,
                "error": str(e),
                "scores": {}
            }
    
    def batch_analyze(self, texts):
        """
        Analyze sentiment for multiple texts at once
        
        Args:
            texts (list): List of texts to analyze
            
        Returns:
            list: List of sentiment analysis results
        """
        return [self.analyze(text) for text in texts]
