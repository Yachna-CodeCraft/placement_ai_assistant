# placement_ai_assistant
An AI-powered assistant that helps students prepare for technical interviews using **RAG (Retrieval-Augmented Generation)** and **Semantic Search**.

---

## 🔍 Problem
Students struggle to quickly find relevant concepts from large PDFs like DSA, DBMS, and OS notes.

---

## 💡 Solution
This system:
- Converts PDFs into embeddings
- Stores them in a vector database (FAISS)
- Retrieves relevant chunks based on user query
- Returns context-aware answers

---

## ⚙️ Tech Stack
- Python
- LangChain
- FAISS (Vector DB)
- Sentence Transformers (Embeddings)
- Streamlit (UI)

---

## 🧠 How it works
1. Load PDFs  
2. Split into chunks  
3. Convert to embeddings  
4. Store in FAISS  
5. Retrieve top-k relevant chunks  
6. Display results  

---

## ▶️ Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
