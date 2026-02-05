import streamlit as st
import pdfplumber
from transformers import pipeline

# Page settings
st.set_page_config(
    page_title="PDF Q&A",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 1px solid #333;
    }

    [data-testid="stSidebar"] * {
        color: #e0e0e0 !important;
    }

    /* Main content */
    .main .block-container {
        padding-top: 2rem;
    }

    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.5rem;
    }

    .sub-header {
        font-size: 1.1rem;
        color: #a0a0a0;
        text-align: center;
        margin-bottom: 2rem;
    }

    .answer-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }

    .question-box {
        background: rgba(255, 255, 255, 0.05);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
        color: #e0e0e0;
    }

    /* Text colors */
    .stMarkdown, .stMarkdown p, h1, h2, h3, h4, h5, h6 {
        color: #e0e0e0 !important;
    }

    /* Input fields */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid #444;
        border-radius: 10px;
        color: #e0e0e0;
        padding: 0.75rem;
    }

    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
    }

    /* Buttons */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 10px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 1rem;
        border: 2px dashed #444;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        color: #e0e0e0 !important;
    }

    /* Text area */
    .stTextArea textarea {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid #444;
        color: #e0e0e0;
        border-radius: 10px;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.05);
        padding: 1rem;
        border-radius: 10px;
    }

    [data-testid="stMetricValue"] {
        color: #667eea !important;
    }

    /* Spinner */
    .stSpinner > div {
        border-color: #667eea !important;
    }

    /* Success/Warning/Error messages */
    .stSuccess, .stWarning, .stError, .stInfo {
        border-radius: 10px;
    }

    /* Welcome card */
    .welcome-card {
        text-align: center;
        padding: 3rem;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        border: 1px solid #333;
        backdrop-filter: blur(10px);
    }

    .welcome-card h2 {
        color: #667eea !important;
    }
</style>
""", unsafe_allow_html=True)

# Model loading
@st.cache_resource
def load_model():
    return pipeline('question-answering', model='distilbert-base-uncased-distilled-squad')

# Extract text from PDF
@st.cache_data
def extract_text(pdf_file):
    text = ''
    page_count = 0
    with pdfplumber.open(pdf_file) as pdf:
        page_count = len(pdf.pages)
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + '\n'
    return text, page_count

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'pdf_text' not in st.session_state:
    st.session_state.pdf_text = None

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")

    # PDF upload
    st.markdown("### 📁 Upload PDF")
    uploaded_file = st.file_uploader(
        "Choose a file",
        type="pdf",
        help="Upload the PDF file you want to ask questions about"
    )

    if uploaded_file:
        with st.spinner("📖 Reading PDF..."):
            text, page_count = extract_text(uploaded_file)
            st.session_state.pdf_text = text

        if text.strip():
            st.success("✅ PDF uploaded!")

            # PDF statistics
            st.markdown("### 📊 PDF Info")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Pages", page_count)
            with col2:
                st.metric("Characters", f"{len(text):,}")

            word_count = len(text.split())
            st.metric("Words", f"{word_count:,}")
        else:
            st.error("❌ Could not extract text from PDF")

    st.markdown("---")

    # Clear history
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    This app allows you to ask
    questions about PDF documents.

    **Model:** DistilBERT

    **Developer:** Berke
    """)

# Main content
st.markdown('<h1 class="main-header">📄 PDF Question-Answer Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Upload your PDF and ask questions in English</p>', unsafe_allow_html=True)

if st.session_state.pdf_text:
    # Load model
    with st.spinner("🤖 Loading model..."):
        qa_pipeline = load_model()

    # Two column layout
    col_main, col_preview = st.columns([2, 1])

    with col_main:
        st.markdown("### 💬 Ask a Question")

        # Question input
        question = st.text_input(
            "Your question",
            placeholder="Ask a question in English...",
            label_visibility="collapsed"
        )

        if st.button("🔍 Get Answer", type="primary", use_container_width=True):
            if question:
                with st.spinner("🔎 Searching for answer..."):
                    try:
                        result = qa_pipeline(
                            question=question,
                            context=st.session_state.pdf_text[:4000]
                        )

                        # Add to history
                        st.session_state.chat_history.append({
                            'question': question,
                            'answer': result['answer'],
                            'score': result['score']
                        })

                    except Exception as e:
                        st.error(f"❌ Error: {e}")
            else:
                st.warning("⚠️ Please enter a question")

        # Chat history
        if st.session_state.chat_history:
            st.markdown("### 📜 Chat History")

            for i, chat in enumerate(reversed(st.session_state.chat_history)):
                with st.container():
                    st.markdown(f"""
                    <div class="question-box">
                        <strong>🙋 Question:</strong> {chat['question']}
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown(f"""
                    <div class="answer-box">
                        <strong>🤖 Answer:</strong> {chat['answer']}<br>
                        <small>Confidence: {chat['score']:.1%}</small>
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown("---")

    with col_preview:
        st.markdown("### 📄 PDF Preview")
        with st.expander("View Content", expanded=False):
            preview_text = st.session_state.pdf_text[:2000]
            if len(st.session_state.pdf_text) > 2000:
                preview_text += "..."
            st.text_area(
                "PDF Content",
                preview_text,
                height=400,
                label_visibility="collapsed"
            )

else:
    # If no PDF uploaded
    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div class="welcome-card">
            <h2>👈 To Get Started</h2>
            <p style="font-size: 1.2rem; color: #a0a0a0;">
                Upload a PDF file from the sidebar menu
            </p>
            <br>
            <p style="color: #888;">
                📌 Supported format: PDF<br>
                📌 PDF and questions must be in English
            </p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #555;'>Made with ❤️ using Streamlit & Transformers</p>",
    unsafe_allow_html=True
)
