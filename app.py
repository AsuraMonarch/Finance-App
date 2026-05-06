import streamlit as st
import os
from dotenv import load_dotenv
from chatbot import ChatBot
from sentiment import SentimentAnalyzer
from summarizer import TextSummarizer
from pdf_qa import PDFQnA

# Load environment variables
load_dotenv()

# Set page configuration
st.set_page_config(
    page_title="AI Assistant App",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🤖 AI Assistant")
st.sidebar.markdown("---")

feature = st.sidebar.radio(
    "Select Feature",
    ["Chatbot", "Sentiment Analyzer", "Text Summarizer", "PDF Q&A"],
    help="Choose an AI feature to get started"
)

st.sidebar.markdown("---")
st.sidebar.info(
    "🚀 Multi-functional AI system with NLP, Generative AI, and ML capabilities"
)

# Initialize session state for chatbot history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Feature: Chatbot
if feature == "Chatbot":
    st.title("💬 Chatbot")
    st.markdown("Ask me anything and I'll provide intelligent responses!")
    
    chatbot = ChatBot()
    
    # Display chat history
    if st.session_state.chat_history:
        st.subheader("Chat History")
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.write(f"**You:** {msg['content']}")
            else:
                st.write(f"**Assistant:** {msg['content']}")
        st.markdown("---")
    
    # Input
    col1, col2 = st.columns([4, 1])
    with col1:
        user_input = st.text_input(
            "Your question:",
            placeholder="Type your question here...",
            label_visibility="collapsed"
        )
    with col2:
        send_button = st.button("Send", use_container_width=True)
    
    if send_button and user_input:
        with st.spinner("Thinking..."):
            response = chatbot.get_response(user_input)
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            st.session_state.chat_history.append({"role": "assistant", "content": response})
            st.rerun()
    
    # Clear history button
    if st.session_state.chat_history:
        if st.button("Clear Chat History"):
            st.session_state.chat_history = []
            st.rerun()

# Feature: Sentiment Analyzer
elif feature == "Sentiment Analyzer":
    st.title("😊 Sentiment Analyzer")
    st.markdown("Analyze the sentiment of any text - Positive, Negative, or Neutral")
    
    sentiment_analyzer = SentimentAnalyzer()
    
    text_input = st.text_area(
        "Enter text to analyze:",
        placeholder="Paste your text here...",
        height=200
    )
    
    if st.button("Analyze Sentiment"):
        if text_input.strip():
            with st.spinner("Analyzing..."):
                result = sentiment_analyzer.analyze(text_input)
                
                # Display results
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Sentiment", result["sentiment"])
                with col2:
                    st.metric("Confidence", f"{result['confidence']:.2%}")
                with col3:
                    st.metric("Score", f"{result['score']:.4f}")
                
                st.markdown("---")
                
                # Detailed scores
                st.subheader("Detailed Scores")
                scores = result.get("scores", {})
                for label, score in scores.items():
                    st.progress(score, text=f"{label}: {score:.2%}")
        else:
            st.warning("Please enter some text to analyze")

# Feature: Text Summarizer
elif feature == "Text Summarizer":
    st.title("📝 Text Summarizer")
    st.markdown("Condense long content into concise, meaningful summaries")
    
    summarizer = TextSummarizer()
    
    col1, col2 = st.columns(2)
    
    with col1:
        text_input = st.text_area(
            "Enter text to summarize:",
            placeholder="Paste your long text here...",
            height=250
        )
    
    with col2:
        max_length = st.slider("Summary Length", min_value=50, max_value=500, value=150, step=10)
        min_length = st.slider("Minimum Length", min_value=10, max_value=max_length-10, value=50, step=10)
    
    if st.button("Generate Summary"):
        if text_input.strip():
            with st.spinner("Summarizing..."):
                summary = summarizer.summarize(text_input, max_length=max_length, min_length=min_length)
                
                st.subheader("Original Text")
                st.info(f"Length: {len(text_input.split())} words")
                st.text_area("", value=text_input, disabled=True, height=150)
                
                st.markdown("---")
                
                st.subheader("Summary")
                st.success(f"Length: {len(summary.split())} words")
                st.text_area("", value=summary, disabled=True, height=150)
                
                # Copy button
                st.caption("💡 You can copy the summary from the text area above")
        else:
            st.warning("Please enter some text to summarize")

# Feature: PDF Q&A
elif feature == "PDF Q&A":
    st.title("📄 PDF Q&A")
    st.markdown("Upload a PDF and ask questions about its content")
    
    pdf_qa = PDFQnA()
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    
    if uploaded_file is not None:
        st.success(f"✅ File uploaded: {uploaded_file.name}")
        
        with st.spinner("Processing PDF..."):
            pdf_text = pdf_qa.extract_text_from_pdf(uploaded_file)
            st.session_state.pdf_content = pdf_text
            st.info(f"📊 Extracted {len(pdf_text.split())} words from PDF")
        
        st.markdown("---")
        
        question = st.text_input(
            "Ask a question about the PDF:",
            placeholder="What is this PDF about?..."
        )
        
        if st.button("Get Answer"):
            if question.strip() and "pdf_content" in st.session_state:
                with st.spinner("Finding answer..."):
                    answer = pdf_qa.answer_question(
                        st.session_state.pdf_content,
                        question
                    )
                    
                    st.subheader("Question")
                    st.write(f"**{question}**")
                    
                    st.markdown("---")
                    
                    st.subheader("Answer")
                    st.write(answer)
            elif question.strip():
                st.warning("Please upload a PDF first")
            else:
                st.warning("Please enter a question")
    else:
        st.info("👉 Upload a PDF file to get started")

# Footer
st.markdown("---")
st.caption("🤖 AI Assistant App | Powered by Python, OpenAI, Hugging Face & Streamlit")
