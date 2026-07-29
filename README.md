# 🤖 AI Knowledge Assistant

An AI-powered PDF Question Answering application built with **Streamlit**, **LangChain**, **OpenAI**, **ChromaDB**, and **SQLite**. Users can upload one or more PDF documents, ask natural language questions, and receive context-aware answers based on the uploaded content.

---

## ✨ Features

- 📄 Upload single or multiple PDF documents
- 🧠 AI-powered question answering using OpenAI GPT
- 🔍 Semantic search with ChromaDB
- 💬 Chat interface with conversation history
- 🗂️ Automatic document storage
- 💾 SQLite database for chat and document management
- ⚡ Fast document retrieval using vector embeddings
- 🎨 Clean and interactive Streamlit interface

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- Python
- LangChain

### AI & LLM
- OpenAI GPT
- OpenAI Embeddings (`text-embedding-3-small`)

### Vector Database
- ChromaDB

### Database
- SQLite

### Libraries
- PyPDF
- python-dotenv
- LangChain OpenAI
- LangChain Chroma

---

## 📂 Project Structure

```text
AI-Knowledge-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── database/
│   ├── db.py
│   └── models.py
│
├── document_loader/
│   ├── pdf_loader.py
|   ├──docx_loader.py
|   ├──ppt_loader.py
│   └── text_splitter.py
|   
├── llm/
│   └── openai_chat.py
│
├── vectorstore/
│   └── chroma_store.py
│
├── upload/
│
├── chroma_db/
│
└── chatbot.db
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Knowledge-Assistant.git
cd AI-Knowledge-Assistant
```

---

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 💡 How It Works

1. Upload one or more PDF documents.
2. The application extracts text from each PDF.
3. Text is split into smaller chunks.
4. OpenAI generates embeddings for each chunk.
5. Embeddings are stored in ChromaDB.
6. When a user asks a question:
   - Relevant chunks are retrieved using semantic search.
   - Context is sent to the OpenAI model.
   - The AI generates an accurate response.

---

## 📊 Workflow

```text
Upload PDF
      │
      ▼
Extract Text
      │
      ▼
Split into Chunks
      │
      ▼
Generate Embeddings
      │
      ▼
Store in ChromaDB
      │
      ▼
Ask Question
      │
      ▼
Similarity Search
      │
      ▼
OpenAI GPT
      │
      ▼
Answer
```

---

## 📸 Screenshots

Add screenshots of your application here.

- Home Page
- PDF Upload
- Chat Interface
- AI Response

---

## 🔮 Future Enhancements

- User Authentication
- Multiple Chat Sessions
- Document Deletion
- Conversation Memory
- Citation and Source Highlighting
- Support for DOCX, TXT, and CSV files
- Voice Input
- Dark Mode
- Cloud Deployment

---

 

## 👩‍💻 Author

**Shivani Yadav**

- GitHub: https://github.com/your-username
- LinkedIn: https://www.linkedin.com/in/your-linkedin

---

⭐ If you found this project useful, consider giving it a star on GitHub.
