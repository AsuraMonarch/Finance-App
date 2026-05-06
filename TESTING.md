# Testing Guide

## Unit Testing

Create a file `test_app.py` to test individual components:

```python
import pytest
from sentiment import SentimentAnalyzer
from summarizer import TextSummarizer
from chatbot import ChatBot
from utils import *

class TestSentimentAnalyzer:
    @pytest.fixture
    def analyzer(self):
        return SentimentAnalyzer()
    
    def test_positive_sentiment(self, analyzer):
        result = analyzer.analyze("I love this product! It's amazing!")
        assert result["sentiment"] == "Positive"
        assert result["confidence"] > 0.8
    
    def test_negative_sentiment(self, analyzer):
        result = analyzer.analyze("This is terrible and I hate it.")
        assert result["sentiment"] == "Negative"
        assert result["confidence"] > 0.7
    
    def test_empty_text(self, analyzer):
        result = analyzer.analyze("")
        assert "error" in result or result["confidence"] == 0.0

class TestTextSummarizer:
    @pytest.fixture
    def summarizer(self):
        return TextSummarizer()
    
    def test_summarize_long_text(self, summarizer):
        long_text = "Natural language processing (NLP) is a subfield of linguistics, " \
                   "computer science, and artificial intelligence concerned with the interactions " \
                   "between computers and human language. " * 5
        
        summary = summarizer.summarize(long_text)
        assert len(summary) < len(long_text)
        assert len(summary.split()) > 0
    
    def test_short_text(self, summarizer):
        short_text = "This is a short text."
        result = summarizer.summarize(short_text)
        # Should indicate text is too short
        assert "short" in result.lower() or len(result) > 0

class TestUtilities:
    def test_sanitize_text(self):
        dirty_text = "  This   has   extra    spaces  "
        clean = sanitize_text(dirty_text)
        assert clean == "This has extra spaces"
    
    def test_token_count(self):
        text = "This is a test"
        tokens = count_tokens_approximate(text)
        assert tokens > 0
        assert tokens < len(text)
    
    def test_reading_time(self):
        long_text = " ".join(["word"] * 1000)
        time = estimate_reading_time(long_text)
        assert time > 0
        assert time == pytest.approx(5.0, rel=0.1)
    
    def test_text_stats(self):
        text = "Hello world. This is a test."
        stats = get_summary_stats(text)
        assert stats["word_count"] == 6
        assert stats["sentence_count"] >= 2

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

## Run Tests

```bash
# Install pytest
pip install pytest

# Run all tests
pytest

# Run specific test
pytest test_app.py::TestSentimentAnalyzer::test_positive_sentiment

# Run with coverage
pip install pytest-cov
pytest --cov=. test_app.py
```

## Manual Testing

### 1. Test Chatbot
- [ ] Ask a question
- [ ] Verify response is relevant
- [ ] Check conversation history
- [ ] Clear chat history
- [ ] Test with different question types

### 2. Test Sentiment Analyzer
- [ ] Test with positive text
- [ ] Test with negative text
- [ ] Test with neutral text
- [ ] Test with empty text
- [ ] Verify confidence scores

### 3. Test Text Summarizer
- [ ] Test with long text
- [ ] Test with short text
- [ ] Adjust summary length
- [ ] Verify summary is shorter than original
- [ ] Check summary quality

### 4. Test PDF Q&A
- [ ] Upload valid PDF
- [ ] Extract text successfully
- [ ] Ask questions about content
- [ ] Test with invalid PDF
- [ ] Verify question answering accuracy

## Performance Testing

```python
# Time how long operations take
from utils import performance_test

result = performance_test(text_size=1000)
print(f"Processing time: {result['stats']}")
```

## Integration Testing

Test end-to-end workflows:

```python
def test_full_workflow():
    # Initialize all components
    chatbot = ChatBot()
    analyzer = SentimentAnalyzer()
    summarizer = TextSummarizer()
    
    # Test chatbot
    response = chatbot.get_response("What is AI?")
    assert len(response) > 0
    
    # Test sentiment on response
    sentiment = analyzer.analyze(response)
    assert sentiment["sentiment"] in ["Positive", "Negative"]
    
    # Test summarization
    summary = summarizer.summarize(response)
    assert len(summary) < len(response)
```

## Checklist

- [ ] All imports work
- [ ] API key is valid
- [ ] Models download successfully
- [ ] All features are accessible
- [ ] No console errors
- [ ] Responses are relevant
- [ ] UI elements are functional
- [ ] Performance is acceptable

## Common Issues

### Model not found
```bash
# Download models manually
from transformers import AutoTokenizer, AutoModel
model_name = "distilbert-base-uncased-finetuned-sst-2-english"
AutoTokenizer.from_pretrained(model_name)
AutoModel.from_pretrained(model_name)
```

### Out of memory
```python
# Use smaller models or reduce batch size
# Edit sentiment.py to use:
# "distilbert-base-uncased" instead of full model
```

### Slow responses
```python
# Use CPU instead of GPU if having issues
import os
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'  # Force CPU
```

## Coverage Goals

- [ ] 80%+ code coverage
- [ ] All major features tested
- [ ] Edge cases handled
- [ ] Error messages tested
- [ ] Performance acceptable

---

**Happy Testing! 🧪**
