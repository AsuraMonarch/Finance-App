# 🚀 Quick Start Guide

## Get Started in 5 Minutes

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Get OpenAI API Key
- Visit: https://platform.openai.com/api-keys
- Create a new API key
- Copy the key

### 3️⃣ Configure Environment
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your_key_here
```

### 4️⃣ Run the App
```bash
streamlit run app.py
```

### 5️⃣ Start Using!
- Open http://localhost:8501 in your browser
- Select a feature from the sidebar
- Enjoy! 🎉

## Features at a Glance

| Feature | What it does |
|---------|-------------|
| 💬 Chatbot | Ask questions, get AI responses |
| 😊 Sentiment Analyzer | Determine if text is positive/negative |
| 📝 Summarizer | Condense long text into summaries |
| 📄 PDF Q&A | Upload PDF and ask questions |

## Common Commands

```bash
# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Mac/Linux)
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Run the app
streamlit run app.py

# Deactivate virtual environment
deactivate
```

## First Time Setup?

1. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

2. **Activate it**
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

3. **Install packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup API key** (in `.env` file)
   ```
   OPENAI_API_KEY=sk-...
   ```

5. **Run app**
   ```bash
   streamlit run app.py
   ```

## Need Help?

- **Missing OPENAI_API_KEY?** → Check your `.env` file
- **Slow startup?** → Models are downloading (first time only)
- **API errors?** → Verify your API key is valid at platform.openai.com
- **PDF not working?** → Make sure PDF file is readable and not corrupted

## 💰 Pricing Notes

- ✅ Sentiment & Summarizer: **FREE** (runs locally)
- 💵 Chatbot & PDF Q&A: **Paid** (uses OpenAI API)
- Check OpenAI pricing: https://openai.com/pricing

## 🎯 Next Steps

1. Try each feature to understand capabilities
2. Experiment with different inputs
3. Check logs for any issues
4. Customize models if needed (see README.md)

Enjoy your AI Assistant! 🤖
