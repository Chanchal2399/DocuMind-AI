# DocuMind AI – RAG Document Q&A Chatbot

An AI-powered chatbot that allows users to upload PDF documents and ask questions based on their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-based answers with page references.

## 🚀 Features

- Upload multiple PDF documents.
- Extract text from PDF files.
- Split documents into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store and search document embeddings using FAISS.
- Retrieve relevant information based on user questions.
- Generate answers using Groq LLM.
- Display source references with PDF filenames and page numbers.
- Interactive chatbot interface built with Streamlit.
- Chat history during the app session.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **PDF Processing:** PyPDF
- **Embeddings:** Sentence Transformers (all-MiniLM-L6-v2)
- **Vector Database:** FAISS
- **LLM API:** Groq
- **Numerical Computing:** NumPy
- **Environment Management:** python-dotenv

## ⚙️ How It Works

1. **PDF Upload:** Users upload one or more PDF documents.
2. **Text Extraction:** Text is extracted from PDF pages using PyPDF.
3. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts text chunks into numerical vectors.
5. **Vector Storage:** FAISS stores the vectors for similarity search.
6. **Retrieval:** Relevant chunks are retrieved based on the user's question.
7. **Answer Generation:** Groq LLM generates an answer using the retrieved context.

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── rag_pipeline.py
├── test_pdf.py
├── sample.pdf
├── requirements.txt
├── .gitignore
└── .env
```

**Note:** The `.env` file is kept locally and is not uploaded to GitHub.

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Chanchal2399/DocuMind-AI.git
```

### 2. Navigate to the Project Folder

```bash
cd DocuMind-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Groq API Key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded from Git using `.gitignore`.
- For Streamlit Cloud deployment, configure the API key using Streamlit Secrets.

## 📌 Future Improvements

- Support for additional document formats.
- Improved conversational memory.
- Better document management.
- Enhanced retrieval accuracy.

## 👩‍💻 Author

**Chanchal Sharma**

GitHub: [Chanchal2399](https://github.com/Chanchal2399)

---

⭐ If you find this project useful, consider giving it a star!