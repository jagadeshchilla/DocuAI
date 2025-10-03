# DocuAI 📄🤖

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-orange.svg)](https://ai.google.dev/)
[![LangChain](https://img.shields.io/badge/LangChain-0.3+-purple.svg)](https://langchain.com/)
[![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-red.svg)](https://github.com/facebookresearch/faiss)
[![PyPDF2](https://img.shields.io/badge/PyPDF2-Document%20Processing-yellow.svg)](https://pypdf2.readthedocs.io/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)](https://github.com/yourusername/docuai)

> **Transform your PDF documents into intelligent insights. Ask questions and get accurate answers using advanced AI technology.**

DocuAI is a powerful web application that allows you to upload PDF documents and ask questions about their content using Google's Gemini AI. The application processes documents using advanced text splitting, vector embeddings, and similarity search to provide accurate, context-aware answers.

## 🖼️ Application Screenshot

![DocuAI Interface](image.png)

*Clean, modern interface with drag-and-drop PDF upload and intelligent question answering*

## ✨ Features

- 📄 **PDF Document Processing** - Upload and process multiple PDF files simultaneously
- 🤖 **AI-Powered Q&A** - Ask questions and get intelligent answers using Google Gemini AI
- 🔍 **Semantic Search** - Advanced vector-based document search using FAISS
- 🎨 **Modern UI** - Clean, responsive interface with drag-and-drop functionality
- ⚙️ **Easy Configuration** - Simple API key setup through the settings panel
- 📱 **Responsive Design** - Works seamlessly on desktop and mobile devices
- 🔒 **Secure** - API keys stored locally, never shared
- ⚡ **Fast Processing** - Optimized document chunking and vector storage

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Google Gemini API key ([Get yours here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/docuai.git
   cd docuai
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create a .env file
   echo "GOOGLE_API_KEY=your_api_key_here" > .env
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:5000`

## 📖 Usage

### 1. Configure API Key
- Click the settings icon (⚙️) in the top navigation
- Enter your Google Gemini API key
- Save the settings

### 2. Upload Documents
- Drag and drop PDF files onto the upload area, or click to browse
- Select multiple PDF files if needed
- Click "Process Documents" to analyze the content

### 3. Ask Questions
- Type your question in the text area
- Use the quick suggestion tags for common queries
- Click "Get Answer" to receive AI-powered responses

### 4. Manage Responses
- Copy answers to clipboard
- Export responses as text files
- Clear the response area for new questions

## 🛠️ Technology Stack

### Core Technologies
- **Backend**: Flask (Python web framework)
- **AI Model**: Google Gemini (Gemma 3 27B IT)
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Text Processing**: LangChain with RecursiveCharacterTextSplitter
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Custom CSS with Font Awesome icons
- **Document Processing**: PyPDF2

### Advanced Concepts
- **RAG (Retrieval-Augmented Generation)**: Combines document retrieval with AI generation
- **Vector Embeddings**: Text-to-vector conversion using Google's text-embedding-004 model
- **Semantic Search**: Context-aware document search beyond keyword matching
- **Chunking Strategy**: Recursive character splitting with overlap for context preservation
- **Similarity Search**: Cosine similarity-based document retrieval
- **Prompt Engineering**: Custom prompt templates for optimal AI responses
- **Memory Management**: Efficient handling of large documents through chunking
- **Asynchronous Processing**: Non-blocking document processing pipeline

## 📁 Project Structure

```
docuai/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/
│   │   └── main.css      # Custom styles
│   └── js/               # JavaScript files (if any)
├── uploads/              # Temporary file storage
└── faiss_index/          # Vector database storage
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
FLASK_SECRET_KEY=your_secret_key_here
```

### Application Settings

The application includes several configurable options accessible through the settings panel:

- **API Key Management**: Secure storage and validation
- **Auto-processing**: Automatically process documents after upload
- **History Saving**: Save conversation history locally

## 🔧 API Endpoints

### Core Endpoints
- `GET /` - Main application interface
- `POST /upload` - Upload and process PDF documents
- `POST /ask` - Submit questions and receive answers
- `POST /configure-api` - Configure Google Gemini API key

### Request/Response Formats

#### Upload Endpoint (`POST /upload`)
```json
// Request: multipart/form-data
{
  "files": ["file1.pdf", "file2.pdf"]
}

// Response: Redirect with flash message
```

#### Ask Endpoint (`POST /ask`)
```json
// Request
{
  "question": "What is the main topic discussed?",
  "api_key": "your_gemini_api_key"
}

// Response
{
  "answer": "Based on the document content..."
}
```

#### Configure API Endpoint (`POST /configure-api`)
```json
// Request
{
  "api_key": "your_gemini_api_key"
}

// Response
{
  "message": "API key configured successfully"
}
```

## 📊 Performance & Optimization

### Performance Metrics
- **Document Processing**: ~2-5 seconds per PDF (depending on size)
- **Question Answering**: ~1-3 seconds per query
- **Memory Usage**: Optimized chunking reduces memory footprint
- **Concurrent Users**: Supports multiple simultaneous sessions

### Optimization Strategies
- **Chunk Size Optimization**: 10,000 characters with 1,000 character overlap
- **Vector Index Caching**: FAISS index persistence for faster subsequent queries
- **Lazy Loading**: Documents processed only when needed
- **Memory Management**: Automatic cleanup of temporary files
- **Batch Processing**: Multiple PDFs processed in single operation
- **Connection Pooling**: Efficient API call management

## 🔒 Security

- API keys are stored locally in browser localStorage
- No data is transmitted to external servers except Google Gemini API
- Temporary files are automatically cleaned up after processing
- Secure filename handling prevents path traversal attacks

## 🐛 Troubleshooting & Advanced Configuration

### Common Issues

1. **API Key Not Working**
   - Verify your Google Gemini API key is valid
   - Check if you have sufficient API quota
   - Ensure the key has proper permissions
   - Test API key with Google AI Studio

2. **Documents Not Processing**
   - Verify PDF files are not corrupted
   - Check file size limits (recommended: < 50MB per file)
   - Ensure sufficient disk space for temporary files
   - Verify PDF contains extractable text (not scanned images)

3. **Slow Performance**
   - Large documents may take longer to process
   - Consider splitting very large PDFs into smaller chunks
   - Check your internet connection for API calls
   - Monitor memory usage during processing

4. **Vector Search Issues**
   - Ensure FAISS index is properly created
   - Check if embeddings are being generated correctly
   - Verify chunk overlap settings for context preservation

### Advanced Configuration

#### Custom Chunking Parameters
```python
# Modify in app.py
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=15000,        # Increase for longer context
    chunk_overlap=2000,      # Increase for better context preservation
    separators=["\n\n", "\n", " ", ""]  # Custom separators
)
```

#### Model Configuration
```python
# Different Gemini models
model = ChatGoogleGenerativeAI(
    model="models/gemini-1.5-pro",  # More capable model
    temperature=0.1,                # Lower for more focused answers
    google_api_key=api_key
)
```

#### Embedding Model Options
```python
# Alternative embedding models
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004",  # Current model
    google_api_key=api_key
)
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt

# Run in development mode
export FLASK_ENV=development
python app.py
```

## 🧠 AI/ML Concepts & Architecture

### Retrieval-Augmented Generation (RAG)
DocuAI implements a sophisticated RAG pipeline that combines document retrieval with AI generation:

1. **Document Ingestion**: PDFs are processed and chunked into manageable pieces
2. **Embedding Generation**: Text chunks are converted to vector embeddings using Google's text-embedding-004 model
3. **Vector Storage**: Embeddings are stored in FAISS for efficient similarity search
4. **Query Processing**: User questions are embedded and matched against document chunks
5. **Context Retrieval**: Most relevant chunks are retrieved based on cosine similarity
6. **Answer Generation**: Gemini AI generates answers using retrieved context and custom prompts

### Vector Search & Similarity
- **Embedding Model**: Google's text-embedding-004 (768-dimensional vectors)
- **Similarity Metric**: Cosine similarity for semantic matching
- **Index Type**: FAISS IndexFlatIP (Inner Product) for fast retrieval
- **Chunk Strategy**: Recursive character splitting with overlap preservation

### Prompt Engineering
Custom prompt templates optimize AI responses:
```python
prompt_template = """
Answer the question as detailed as possible from the provided context, 
make sure to provide the answer all details, if answer is not in the
provided context just say, "answer is not available in the context", 
don't provide the wrong answer
context: \n{context}\n
question: \n{question}\n
Answer:
"""
```

### Model Configuration
- **Primary Model**: Google Gemini (Gemma 3 27B IT)
- **Temperature**: 0.3 (balanced creativity and accuracy)
- **Chain Type**: "stuff" (concatenates all retrieved documents)
- **Context Window**: Optimized for retrieved document chunks

## 🙏 Acknowledgments

- [Google Gemini AI](https://ai.google.dev/) for providing the AI capabilities
- [LangChain](https://langchain.com/) for the document processing framework
- [FAISS](https://github.com/facebookresearch/faiss) for vector similarity search
- [Flask](https://flask.palletsprojects.com/) for the web framework

