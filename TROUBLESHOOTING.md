# 🔧 Troubleshooting Guide

Common issues and their solutions.

## Setup Issues

### ❌ "ModuleNotFoundError: No module named..."

**Solution:**
```bash
# Make sure virtual environment is activated
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# Install missing packages
pip install -r requirements.txt
```

### ❌ "OPENAI_API_KEY not found"

**Solution:**
1. Create `.env` file in project root:
```
OPENAI_API_KEY=your_key_here
```

2. Verify you're in the correct directory
3. Restart Streamlit app:
```bash
streamlit run app.py
```

### ❌ Python version error

**Solution:**
```bash
# Check Python version (need 3.8+)
python --version

# Install correct version from python.org
# Or use pyenv:
pyenv install 3.9.0
pyenv local 3.9.0
```

## Runtime Issues

### ❌ Streamlit won't start

**Solution:**
```bash
# Kill any existing process
taskkill /F /IM python.exe  # Windows
pkill -f streamlit  # Mac/Linux

# Clear cache
streamlit cache clear

# Run with debug
streamlit run app.py --logger.level=debug
```

### ❌ App is very slow

**Causes & Solutions:**
- **First run?** Models are downloading (~2GB) - wait for completion
- **Low RAM?** Close other applications
- **GPU issues?** Force CPU mode in code:
```python
import os
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'
```

### ❌ Model download fails

**Solution:**
```bash
# Manually download models
python
>>> from transformers import AutoTokenizer, AutoModel
>>> AutoTokenizer.from_pretrained("distilbert-base-uncased-finetuned-sst-2-english")
>>> exit()
```

## Feature-Specific Issues

### 💬 Chatbot

#### ❌ "API key error" or "Invalid API key"

**Solution:**
1. Go to https://platform.openai.com/api-keys
2. Verify your API key is active
3. Check for spaces in `.env`
4. Try regenerating the key

#### ❌ "Rate limit exceeded"

**Solution:**
- Wait a few minutes before retrying
- Check your OpenAI account usage
- Upgrade your plan if needed

#### ❌ Responses don't make sense

**Solution:**
- Try rephrasing your question
- Check OpenAI status: https://status.openai.com
- Clear conversation history and retry

### 😊 Sentiment Analyzer

#### ❌ "Error during sentiment analysis"

**Solution:**
```bash
# Reinstall transformers
pip install --upgrade transformers torch

# Clear cache
import shutil
shutil.rmtree(os.path.expanduser('~/.cache/huggingface'))
```

#### ❌ Wrong sentiment classification

**Solution:**
- DistilBERT model works best with clear positive/negative text
- Use longer text for better accuracy
- Consider using OpenAI's sentiment via API

### 📝 Text Summarizer

#### ❌ "Text is too short to summarize"

**Solution:**
- Provide at least 50 words of content
- Use the summarizer for actual long documents
- Try with a different text

#### ❌ Summary doesn't capture key points

**Solution:**
- BART model may miss specific details
- Try adjusting length sliders
- Use longer source text

### 📄 PDF Q&A

#### ❌ "No text could be extracted"

**Solution:**
1. Verify PDF is not scanned/image-only
   - Try OCR tool first
2. Try different PDF file
3. Check PDF file is not corrupted:
```bash
python -c "from pypdf import PdfReader; PdfReader('file.pdf')"
```

#### ❌ "Questions return irrelevant answers"

**Solution:**
- PDF text might not be extracted properly
- Try a different PDF
- Ask more specific questions
- Check PDF content is in plain text format

#### ❌ "File upload fails"

**Solution:**
```bash
# Check file permissions
# Max upload size is 200MB (configurable in config.toml)

# Reduce PDF size
# Use online tool to compress PDF
```

## Performance Issues

### Memory Usage

```python
# Monitor memory
import psutil
process = psutil.Process()
print(process.memory_info().rss / 1024 / 1024, "MB")

# Solution: Use smaller models
# Edit sentiment.py line 8:
model="distilbert-base-uncased"  # Smaller variant
```

### Slow Model Loading

```bash
# Models cached in ~/.cache/huggingface/
# Delete cache to free space:
rm -rf ~/.cache/huggingface/

# Reinstall packages:
pip install --no-cache-dir -r requirements.txt
```

## Deployment Issues

### ❌ "Module not found" on Heroku/Cloud

**Solution:**
```bash
# Make sure requirements.txt is complete
pip freeze > requirements.txt

# Commit and push again
git add requirements.txt
git commit -m "Update requirements"
git push heroku main
```

### ❌ App crashes after deploy

**Check logs:**
```bash
# Heroku
heroku logs --tail

# Railway
Check the deployment logs in dashboard

# Streamlit Cloud
Check deployment details
```

## Browser/UI Issues

### ❌ "This file is no longer served" (PDF)

**Solution:**
- Reupload the PDF
- Check file size
- Try different browser

### ❌ Buttons not responding

**Solution:**
```bash
# Clear Streamlit cache
streamlit cache clear

# Hard refresh browser
Ctrl+Shift+R (Windows/Linux)
Cmd+Shift+R (Mac)
```

### ❌ UI elements overlapping

**Solution:**
- Resize browser window
- Use full-screen mode
- Update Streamlit:
```bash
pip install --upgrade streamlit
```

## Database/Storage Issues

### ❌ Chat history lost

**Current behavior:** History is session-only (by design)

**To add persistence:**
```python
# Add to app.py
import sqlite3
import json

conn = sqlite3.connect('chat_history.db')
# Save/load history from database
```

## API Quota Issues

### ❌ "Quota exceeded"

**Solution:**
1. Check OpenAI billing: https://platform.openai.com/account/billing/overview
2. Set usage limits: https://platform.openai.com/account/billing/limits
3. Upgrade plan if needed
4. Consider using alternative APIs

## System Issues

### ❌ Port already in use

**Solution:**
```bash
# Find process on port 8501
netstat -ano | findstr :8501  # Windows
lsof -i :8501  # Mac/Linux

# Kill process or use different port
streamlit run app.py --server.port 8502
```

### ❌ Permission denied errors

**Solution:**
```bash
# Windows: Run as Administrator
# Linux/Mac: Use sudo (not recommended)
sudo pip install -r requirements.txt

# Better: Fix permissions
chmod -R 755 /path/to/project
```

## Getting Help

1. **Check documentation:**
   - README.md
   - QUICKSTART.md
   - Feature docs

2. **Review logs:**
   - Terminal output
   - Browser console (F12)
   - Application logs

3. **Search online:**
   - Streamlit docs: https://docs.streamlit.io
   - OpenAI docs: https://platform.openai.com/docs
   - Hugging Face: https://huggingface.co/docs

4. **Common error messages:**

| Error | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError` | Missing dependency | `pip install -r requirements.txt` |
| `OPENAI_API_KEY not found` | No API key set | Create `.env` with key |
| `Connection refused` | Wrong port | Use `--server.port` flag |
| `Out of memory` | Too much data | Reduce input size |
| `Rate limit exceeded` | Too many API calls | Wait or upgrade plan |

## Emergency Fixes

```bash
# Reset everything
rm -rf venv .streamlit __pycache__ .env
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with API key
streamlit run app.py
```

---

**Still stuck? Try:**
1. Google the error message
2. Check Streamlit GitHub issues
3. Review OpenAI status page
4. Ask in community forums

You've got this! 🚀
