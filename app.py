from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from PyPDF2 import PdfReader
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import google.generativeai as genai
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.question_answering import load_qa_chain
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
import tempfile

load_dotenv()

# Global variable to store API key
current_api_key = None

def configure_api_key(api_key):
    """Configure the Google Gemini API key"""
    global current_api_key
    current_api_key = api_key
    if api_key:
        genai.configure(api_key=api_key)
    return api_key

def get_api_key():
    """Get the current API key"""
    global current_api_key
    return current_api_key or os.getenv("GOOGLE_API_KEY")

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.secret_key = 'your-secret-key-here'  # Change this to a random secret key

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_pdf_text(pdf_paths):
    text = ""
    for pdf_path in pdf_paths:
        pdf_reader = PdfReader(pdf_path)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=10000,
        chunk_overlap=1000,
    )
    chunks = text_splitter.split_text(text)
    return chunks

def get_vectorstore(text_chunks):
    api_key = get_api_key()
    if not api_key:
        raise ValueError("API key not configured. Please set your Google Gemini API key in settings.")
    
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004", google_api_key=api_key)
    vectorstore = FAISS.from_texts(text_chunks, embeddings)
    vectorstore.save_local("faiss_index")
    return vectorstore

def get_conversation_chain():
    api_key = get_api_key()
    if not api_key:
        raise ValueError("API key not configured. Please set your Google Gemini API key in settings.")
    
    prompt_template = """
    Answer the question as detailed as possible from the provided context, make sure to provide the answer all details , if answer is not in the
    provided context just say, "answer is not available in the context", don't provide the wrong answer
    context: \n{context}\n
    question: \n{question}\n

    Answer:
    """

    model = ChatGoogleGenerativeAI(model="models/gemma-3-27b-it", temperature=0.3, google_api_key=api_key)

    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    chain = load_qa_chain(llm=model, chain_type="stuff", prompt=prompt)
    return chain

def get_answer(user_question):
    try:
        api_key = get_api_key()
        if not api_key:
            return "Error: API key not configured. Please set your Google Gemini API key in settings."
        
        embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004", google_api_key=api_key)
        new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
        docs = new_db.similarity_search(user_question)
        chain = get_conversation_chain()
        
        response = chain.invoke({"input_documents": docs, "question": user_question}, return_only_outputs=True)
        return response["output_text"]
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    if 'files' not in request.files:
        flash('No files selected')
        return redirect(url_for('index'))
    
    files = request.files.getlist('files')
    
    if not files or all(file.filename == '' for file in files):
        flash('No files selected')
        return redirect(url_for('index'))
    
    pdf_paths = []
    
    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(file_path)
            pdf_paths.append(file_path)
        else:
            flash(f'File {file.filename} is not a valid PDF')
            return redirect(url_for('index'))
    
    try:
        # Process PDFs
        raw_text = get_pdf_text(pdf_paths)
        text_chunks = get_text_chunks(raw_text)
        get_vectorstore(text_chunks)
        
        # Clean up uploaded files
        for path in pdf_paths:
            os.remove(path)
        
        flash('Documents processed successfully!')
    except Exception as e:
        flash(f'Error processing documents: {str(e)}')
    
    return redirect(url_for('index'))

@app.route('/ask', methods=['POST'])
def ask_question():
    data = request.get_json()
    question = data.get('question', '')
    api_key = data.get('api_key', '')
    
    if not question:
        return jsonify({'error': 'No question provided'}), 400
    
    # Configure API key if provided
    if api_key:
        configure_api_key(api_key)
    
    answer = get_answer(question)
    return jsonify({'answer': answer})

@app.route('/configure-api', methods=['POST'])
def configure_api():
    data = request.get_json()
    api_key = data.get('api_key', '')
    
    if not api_key:
        return jsonify({'error': 'API key is required'}), 400
    
    try:
        configure_api_key(api_key)
        return jsonify({'message': 'API key configured successfully'})
    except Exception as e:
        return jsonify({'error': f'Failed to configure API key: {str(e)}'}), 400

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)