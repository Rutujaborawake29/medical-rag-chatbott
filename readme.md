# Medical RAG Chatbot

## Overview

The Medical RAG Chatbot is a Retrieval-Augmented Generation (RAG) application designed to answer medical queries using information retrieved from domain-specific PDF documents. The application combines semantic search with Google's Gemini large language model to generate context-aware and reliable responses.

The project demonstrates a modular AI application architecture by separating document ingestion, preprocessing, vector storage, retrieval, prompt engineering, and application logic into independent components.

---

## Features

* Retrieval-Augmented Generation (RAG) pipeline
* PDF document ingestion
* Document chunking using LangChain text splitters
* Semantic embeddings using Hugging Face models
* FAISS vector database for efficient similarity search
* Google Gemini integration for response generation
* FastAPI backend for API services
* Simple web interface for user interaction
* Modular and maintainable project structure

---

## Technology Stack

| Category             | Technology                         |
| -------------------- | ---------------------------------- |
| Programming Language | Python                             |
| Framework            | FastAPI                            |
| LLM                  | Google Gemini                      |
| AI Framework         | LangChain                          |
| Embedding Model      | Hugging Face Sentence Transformers |
| Vector Database      | FAISS                              |
| Frontend             | HTML, CSS                          |
| Version Control      | Git, GitHub                        |

---

## Project Structure

```text
medical-rag-chatbott/
│
├── app.py                      # FastAPI application entry point
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── loader.py               # Document loading
│   ├── chunk.py                # Text chunking
│   ├── vectordb.py             # Vector database creation
│   ├── retriever.py            # Retrieval pipeline
│   └── __init__.py
│
├── promptservice/
│   ├── prompt.py               # Prompt template
│   └── __init__.py
│
├── setting/
│   ├── config.py               # Application configuration
│   └── __init__.py
│
└── templates/
    └── index.html              # User interface
```

---

## System Architecture

```
PDF Documents
      │
      ▼
Document Loader
      │
      ▼
Text Splitter
      │
      ▼
Embedding Model
      │
      ▼
FAISS Vector Store
      │
      ▼
Retriever
      │
      ▼
Prompt Template
      │
      ▼
Google Gemini
      │
      ▼
Generated Response
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Rutujaborawake29/medical-rag-chatbott.git
```

### Navigate to the Project Directory

```bash
cd medical-rag-chatbott
```

### Create a Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=your_google_api_key
```

---

## Running the Application

Start the FastAPI server using:

```bash
uvicorn app:app --reload
```

The application will be available at:

```
http://127.0.0.1:8000
```

---

## Workflow

1. Load medical PDF documents.
2. Split documents into semantically meaningful chunks.
3. Generate vector embeddings using a Hugging Face embedding model.
4. Store embeddings in a FAISS vector database.
5. Retrieve the most relevant document chunks based on the user query.
6. Construct a context-aware prompt.
7. Generate the final response using Google's Gemini model.

---

## Future Enhancements

The following improvements are planned for future iterations of the project:

* Support for multiple document formats (PDF, DOCX, TXT, CSV)
* Conversational memory
* Logging and monitoring
* Docker containerization
* Redis caching
* Streaming responses
* Authentication and authorization
* Unit and integration testing
* CI/CD pipeline
* Cloud deployment
* Persistent vector database support

---

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature/feature-name
```

3. Commit your changes.

```bash
git commit -m "Add feature"
```

4. Push the branch.

```bash
git push origin feature/feature-name
```

5. Open a Pull Request.

---

## Author

**Rutuja Borawake**

GitHub: https://github.com/Rutujaborawake29


