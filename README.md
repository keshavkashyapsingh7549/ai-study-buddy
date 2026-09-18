# 🤖 AI Study Buddy

> An AI-powered study assistant that helps students learn from their study materials through document-based question answering, summarization, and quiz generation.

## 📌 Overview

**AI Study Buddy** is an AI-powered learning assistant designed to help students interact with their study materials more effectively.

Users can provide study documents, and the application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from the uploaded content and generate useful responses.

The system can help students with:

* Asking questions about study materials
* Summarizing documents
* Generating quizzes
* Finding relevant information from uploaded PDFs

## ✨ Features

* 📄 Upload and process PDF study materials
* 💬 Ask questions about uploaded documents
* 🔎 Retrieval-Augmented Generation (RAG)
* 🧠 Semantic document search
* 📝 Document summarization
* ❓ AI-generated quizzes
* 📚 Context-aware answers
* ⚡ Interactive Streamlit interface
* 🔐 API-key based LLM integration

## 🏗️ How It Works

```text
                User
                  │
                  ▼
          Upload Study Material
                  │
                  ▼
             PDF Loader
                  │
                  ▼
           Text Extraction
                  │
                  ▼
              Chunking
                  │
                  ▼
          HuggingFace Embeddings
                  │
                  ▼
              FAISS
          Vector Database
                  │
                  ▼
          Relevant Retrieval
                  │
                  ▼
             LLM / Groq
                  │
                  ▼
       Context-Aware Response
                  │
                  ▼
                User
```

## 🧠 RAG Pipeline

The application uses a Retrieval-Augmented Generation pipeline.

### 1. Document Loading

PDF documents are loaded and their text content is extracted.

### 2. Text Splitting

Large documents are divided into smaller chunks so that relevant sections can be retrieved efficiently.

### 3. Embeddings

The document chunks are converted into numerical vector representations using **HuggingFace embeddings**.

### 4. Vector Storage

The generated embeddings are stored in **FAISS** for efficient similarity search.

### 5. Retrieval

When the user asks a question, the system searches the vector database for the most relevant document chunks.

### 6. Generation

The retrieved context is provided to the LLM, which generates the final response.

```text
Question
   ↓
Embedding
   ↓
Similarity Search
   ↓
Relevant Chunks
   ↓
LLM + Context
   ↓
Answer
```

## 🛠️ Tech Stack

### Programming Language

* Python

### Frontend

* Streamlit

### AI / LLM

* Groq API
* Large Language Models

### RAG

* LangChain
* Retrieval-Augmented Generation

### Embeddings

* HuggingFace Embeddings

### Vector Database

* FAISS

### Document Processing

* PyPDF / PDF Loader

## 📂 Project Structure

```text
AI-Study-Buddy/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── ...
│
├── modules/
│   └── ...
│
└── ...
```

> Update this structure according to the actual files in your repository.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
```

### 2. Navigate to the project

```bash
cd AI-Study-Buddy
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Never upload your real API key to GitHub.

Add the following to `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 Example Workflow

### Step 1

Upload a study PDF.

### Step 2

The application processes the document.

### Step 3

The document is divided into chunks and converted into embeddings.

### Step 4

Ask a question about the document.

Example:

```text
"What are the main advantages of operating systems?"
```

### Step 5

The RAG pipeline retrieves relevant information and generates an answer based on the uploaded material.

## 📝 Quiz Generation

The application can generate questions from the uploaded study material.

Example:

```text
Question:
Which of the following is a primary function of an operating system?

A. Managing hardware resources
B. Designing websites
C. Creating databases
D. Compressing images
```

This allows students to use their own study materials for active learning and revision.

## 📄 Summarization

The application can summarize uploaded study materials to help users quickly understand important concepts.

The summarization workflow uses the document content as context rather than relying only on general model knowledge.

## 📸 Screenshots

Add screenshots of the application here.

### Main Interface

```text
Add screenshot here
```

### PDF Upload

```text
Add screenshot here
```

### Question Answering

```text
Add screenshot here
```

### Quiz Generation

```text
Add screenshot here
```

## 🎥 Demo

**Live Demo:** Add your deployed application URL.

**Demo Video:** Add your demo video URL.

## 🧪 Testing

Important components that should be tested include:

* PDF loading
* Text extraction
* Text chunking
* Embedding generation
* Vector search
* Retrieval
* LLM response generation
* Invalid input handling

If tests are implemented:

```bash
pytest
```

## ⚠️ Error Handling

The application should handle cases such as:

* Invalid PDF files
* Empty documents
* Missing API keys
* API failures
* Unsupported files
* No relevant information found
* LLM service errors

## 🔒 Security

* API keys are stored using environment variables.
* `.env` files are excluded from Git.
* Sensitive credentials should never be committed.
* User documents should be handled carefully.

## 🚧 Challenges

Some of the important challenges involved in building the application include:

* Extracting useful text from PDF documents
* Selecting appropriate chunk sizes
* Generating meaningful embeddings
* Efficient vector similarity search
* Retrieving relevant context
* Providing context-aware LLM responses
* Handling API and document-processing errors

## 📚 What I Learned

Through this project, I learned about:

* Retrieval-Augmented Generation
* Vector embeddings
* Semantic search
* FAISS vector databases
* LangChain
* LLM integration
* PDF document processing
* Prompt construction
* Streamlit application development
* Building end-to-end GenAI applications

## 🔮 Future Improvements

* Support for multiple document formats
* Conversation memory
* Better retrieval strategies
* Hybrid search
* Reranking
* Source citations for retrieved information
* User authentication
* Persistent vector databases
* Automated evaluation of RAG responses
* Improved quiz generation
* Deployment with production-grade infrastructure

## 🤝 Contributing

Contributions and suggestions are welcome.

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Make your changes
4. Test the application
5. Commit your changes

```bash
git commit -m "feat: add new feature"
```

6. Push the branch
7. Create a Pull Request

## 📄 License

This project is currently intended as a personal/portfolio project.

## 👨‍💻 Author

**Keshav Kumar**

B.Tech Information Technology Student

Interested in:

* Software Engineering
* Backend Development
* Artificial Intelligence
* Machine Learning
* Generative AI
* RAG Applications
