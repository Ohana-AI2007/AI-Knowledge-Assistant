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

 
<img width="500" height="650" alt="Copilot_20260729_225840" src="https://github.com/user-attachments/assets/e1fd75fb-d8fb-4c78-b876-5753748d29bc" />


---

## 📸 Screenshots

Add screenshots of your application here.

- Home Page
<img width="1918" height="906" alt="Screenshot 2026-07-29 225051" src="https://github.com/user-attachments/assets/fcf07bfe-c66c-4eef-803e-b2e4717b22c6" />

- PDF Upload
<img width="1426" height="787" alt="Screenshot 2026-07-29 225129" src="https://github.com/user-attachments/assets/46e602cd-a78f-49bb-8655-ecc4514f23fa" />

- AI Response
<img width="1420" height="892" alt="Screenshot 2026-07-29 225213" src="https://github.com/user-attachments/assets/d1ac3a15-f10d-4a36-9465-dbef97ed2746" />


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

- GitHub: https://github.com/Ohana-AI2007/AI-Knowledge-Assistant
- LinkedIn: https://www.linkedin.com/in/shivani-yadav-30962b369/

---

⭐ If you found this project useful, consider giving it a star on GitHub.
