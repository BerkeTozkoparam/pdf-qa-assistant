# PDF Question-Answer Assistant

A Streamlit-based application that allows you to upload PDF documents and ask questions about their content using the DistilBERT model.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Features

- Upload PDF documents
- Ask questions in English about the PDF content
- Get AI-powered answers with confidence scores
- Modern dark theme UI
- Chat history tracking
- PDF preview and statistics

## Installation

1. Clone the repository:
```bash
git clone https://github.com/BerkeTozkoparam/pdf-qa-assistant.git
cd pdf-qa-assistant
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

## Usage

1. Open the app in your browser (usually `http://localhost:8501`)
2. Upload a PDF file from the sidebar
3. Type your question in English
4. Click "Get Answer" to receive AI-generated answers

## Model

This application uses **DistilBERT** (`distilbert-base-uncased-distilled-squad`), a lightweight version of BERT optimized for question-answering tasks.

> **Note:** PDF documents and questions must be in English for optimal results.

## Tech Stack

- **Streamlit** - Web framework
- **Transformers** - Hugging Face library for NLP
- **pdfplumber** - PDF text extraction
- **PyTorch** - Deep learning backend

## Screenshot

The application features a modern dark gradient UI with:
- Sidebar for settings and PDF upload
- Main area for Q&A interaction
- PDF preview panel

## Developer

**Berke**

## License

MIT License
