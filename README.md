# 🤖 AI Assistant App

A multi-functional AI system combining NLP, Generative AI, and Machine Learning in a single Streamlit application.

## ✨ Features

### 💬 **Chatbot**
- Ask any question and get intelligent responses
- Maintains conversation history
- Powered by OpenAI's GPT-3.5-Turbo
- Clear chat history anytime

### 😊 **Sentiment Analyzer**
- Analyze text sentiment (Positive/Negative/Neutral)
- Get confidence scores
- Detailed sentiment breakdowns
- Uses DistilBERT from Hugging Face

### 📝 **Text Summarizer**
- Condense long content into meaningful summaries
- Adjustable summary length
- Handles long texts with chunking
- Powered by Facebook's BART model

### 📄 **PDF Q&A** (Advanced)
- Upload PDF files
- Extract text automatically
- Ask questions about PDF content
- Get context-aware answers

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **LLM**: OpenAI GPT-3.5-Turbo
- **NLP Models**: Hugging Face Transformers
- **ML**: Scikit-learn
- **PDF Processing**: PyPDF
- **Python**: 3.8+

## 📋 Requirements

- Python 3.8 or higher
- OpenAI API key (for Chatbot and PDF Q&A)
- Internet connection for downloading models

## 🚀 Quick Start

### Option 1: Run Demo (No Installation Required)
```bash
# Start the demo server
python simple_server.py
# Open http://localhost:8000 in your browser
```

### Option 2: Full Installation (Requires Dependencies)
```bash
# Install dependencies
pip install -r requirements.txt

# Set up your OpenAI API key
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Run the full app
streamlit run app.py
```

## 📖 Usage

1. **Chatbot**: Type any question in the chat interface
2. **Sentiment Analysis**: Paste text to analyze emotions
3. **Text Summarization**: Input long text for concise summaries
4. **PDF Q&A**: Upload PDF files and ask questions about their content

## 🎯 Demo Features

The app includes a simplified HTML demo (`index_simple.html`) that showcases the interface without requiring full dependency installation. Perfect for presentations and client demos!

## 📁 Project Structure

```
ai-assistant-app/
├── app.py                 # Main Streamlit application
├── chatbot.py            # OpenAI-powered conversation handler
├── sentiment.py          # Sentiment analysis with DistilBERT
├── summarizer.py         # Text summarization with BART
├── pdf_qa.py            # PDF processing and Q&A
├── config.py            # Configuration settings
├── utils.py             # Helper functions
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
├── index_simple.html   # Demo interface (no dependencies needed)
├── simple_server.py    # Demo server script
└── README.md           # This file
```
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Add your OpenAI API key:
   - Get API key from: https://platform.openai.com/api-keys
   - Edit `.env` and add your key:
```
OPENAI_API_KEY=your_actual_api_key_here
```

## 🎯 Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📖 Usage Guide

### **Chatbot**
1. Select "Chatbot" from the sidebar
2. Type your question in the input field
3. Click "Send" to get a response
4. View chat history
5. Use "Clear Chat History" to start fresh

### **Sentiment Analyzer**
1. Select "Sentiment Analyzer" from the sidebar
2. Paste text you want to analyze
3. Click "Analyze Sentiment"
4. View results with confidence scores and detailed breakdowns

### **Text Summarizer**
1. Select "Text Summarizer" from the sidebar
2. Paste long text
3. Adjust summary length using sliders
4. Click "Generate Summary"
5. View original and summarized text side by side

### **PDF Q&A**
1. Select "PDF Q&A" from the sidebar
2. Upload a PDF file
3. Ask any question about the PDF content
4. Get instant answers based on the document

## 📁 Project Structure

```
ai-assistant-app/
│
├── app.py                 # Main Streamlit application
├── chatbot.py             # Chatbot module (OpenAI)
├── sentiment.py           # Sentiment analyzer (Hugging Face)
├── summarizer.py          # Text summarizer (Hugging Face)
├── pdf_qa.py             # PDF Q&A module
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## 🔑 API Keys

### OpenAI API
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy the key to `.env` file as `OPENAI_API_KEY`

**Cost**: OpenAI uses pay-as-you-go pricing. Chatbot and PDF Q&A features consume tokens.

## ⚙️ Configuration

### Customize Models
Edit the model names in each module:
- **Chatbot**: Change `self.model = "gpt-3.5-turbo"` in `chatbot.py`
- **Sentiment**: Change model in `sentiment.py` line 8
- **Summarizer**: Change model in `summarizer.py` line 8
- **PDF Q&A**: Uses same OpenAI model as Chatbot

### Adjust Parameters
- **Temperature**: Control response creativity (0.0-1.0)
- **Max tokens**: Limit response length
- **Summary length**: Adjust in Streamlit sliders

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- Make sure you created `.env` file
- Verify your API key is correct
- Restart the Streamlit app

### Models not downloading
- First run will download models (~2GB)
- Ensure stable internet connection
- Check available disk space

### Slow performance
- Consider using GPU for faster inference
- Reduce text length for summarization
- Use smaller models if needed

## 🎓 Learning Points

This project demonstrates:
- ✅ Using OpenAI API for generative AI
- ✅ Hugging Face Transformers for NLP
- ✅ Building ML pipelines
- ✅ Creating web apps with Streamlit
- ✅ Handling files and PDFs
- ✅ API integration
- ✅ Environment configuration
- ✅ Error handling

## 📚 Resources

- [Streamlit Docs](https://docs.streamlit.io)
- [OpenAI API](https://platform.openai.com/docs)
- [Hugging Face](https://huggingface.co)
- [Transformers Documentation](https://huggingface.co/docs/transformers/)

## 🤝 Contributing

Feel free to enhance this project by:
- Adding new AI features
- Improving UI/UX
- Optimizing performance
- Adding more model options

## 📝 License

This project is open source and available under the MIT License.

## ⚠️ Important Notes

1. **API Costs**: Chatbot and PDF Q&A features use OpenAI API and incur costs
2. **Model Downloads**: First run downloads ~2GB of model files
3. **Privacy**: Uploaded PDFs and chat history are not stored
4. **Rate Limits**: OpenAI has rate limits on API calls

## 🚀 Future Enhancements

- [ ] Support for more LLMs (Claude, Llama, etc.)
- [ ] Local model support (offline mode)
- [ ] Chat history export
- [ ] Multiple PDF support
- [ ] Custom model fine-tuning
- [ ] Database integration
- [ ] User authentication
- [ ] API deployment

---

**Made with ❤️ using Python, OpenAI, Hugging Face & Streamlit**
