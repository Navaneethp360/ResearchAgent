# 🧠 AI Research Agent

An autonomous AI agent that can search, reason, remember, and answer — built from scratch using local LLMs and tools.

---

## 🚀 Features

- 🔁 Agent Loop (Decide → Act → Observe → Repeat)
- 🌐 Web Search Tool (real-time information)
- 🧠 Persistent Memory (ChromaDB)
- 🧩 Action-based reasoning (SEARCH / ANSWER)
- 💬 Streamlit UI (interactive + step-by-step thinking)
- 🧹 Clear Memory option in UI

---

## 🏗️ Architecture

User Input  
↓  
Agent (LLM via Ollama)  
↓  
Decision (SEARCH / ANSWER)  
↓  
Tool Execution (Web Search)  
↓  
Memory Storage (ChromaDB)  
↓  
Final Answer  

---

## 🧪 Example Workflow

[Step 1] SEARCH: latest AI agent frameworks  
[Step 2] SEARCH: LangGraph vs AutoGPT  
[Step 3] ANSWER: ...  

---

## 📸 Demo

Add your screenshot here:

<img width="1702" height="667" alt="Screenshot 2026-03-19 at 4 21 05 PM" src="https://github.com/user-attachments/assets/bc4d6377-2c0a-42b4-a587-697309210902" />


---

## ⚙️ Tech Stack

- LLM: Ollama (LLaMA3)
- Backend: Python
- Vector DB: ChromaDB
- UI: Streamlit
- Search: DuckDuckGo (ddgs)

---

## 🛠️ Setup Instructions

### 1. Clone the repo

git clone https://github.com/Navaneethp360/ResearchAgent.git  
cd ResearchAgent  

---

### 2. Create virtual environment

uv venv --python=python3.11  
source .venv/bin/activate  

---

### 3. Install dependencies

uv pip install ollama streamlit chromadb ddgs  

---

### 4. Start Ollama

ollama serve  

Pull model if needed:

ollama pull llama3  

---

### 5. Run the app

streamlit run app.py  

---

## 🧠 Key Learnings

- Built an agentic workflow from scratch  
- Implemented tool-using LLM system  
- Designed memory + retrieval system  
- Understood real-world AI system architecture  

---

## 🚀 Future Improvements

- Arxiv research paper integration  
- Code execution tool  
- Smarter memory (chunking + ranking)  
- Deployment (Streamlit Cloud / Docker)  
- Multi-agent system  

---

## 👤 Author

Navaneeth P  

---

## ⭐ If you like this project

Give it a star ⭐
