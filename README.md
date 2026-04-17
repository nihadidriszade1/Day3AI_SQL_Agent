# 🤖 AI SQL Agent (LangChain + Groq + Streamlit)

An intelligent AI-powered SQL Agent that converts natural language questions into SQL queries, executes them on a database, and returns human-readable answers.

---

## 🚀 How It Works

User → asks a question in natural language
⬇️
LLM (Groq - Llama 3.3) → understands the intent
⬇️
LangChain Agent → generates SQL query
⬇️
SQLite Database → executes the query
⬇️
AI → returns a clean, human-readable answer

---

## 🛠️ Tech Stack

* **LLM:** Groq (Llama 3.3 70B)
* **Framework:** LangChain (SQL Agent Toolkit)
* **Database:** SQLite
* **Frontend:** Streamlit
* **Language:** Python

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-sql-agent.git
cd ai-sql-agent
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Key Setup

Get your Groq API key and set it in `agent.py`:

```python
import os
os.environ["GROQ_API_KEY"] = "YOUR_API_KEY"
```

---

## 🗄️ Create Database

```bash
python create_db.py
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 💬 Example Queries

* What is the most expensive product?
* How many products are in the Electronics category?
* What is the average price?
* Show products with rating above 4.7

---

## 🧠 Features

* Natural language to SQL conversion
* Automatic query generation
* Real-time database execution
* Human-readable responses

---

## ⚠️ Limitations

* Uses SQLite only (for now)
* No advanced query optimization
* Basic security (limited protection against destructive queries)

---

## 🚀 Future Improvements

* CSV upload → auto-create tables
* Multi-database support (PostgreSQL, MySQL)
* Data visualization (charts in Streamlit)
* Conversation memory
* REST API integration

---

## 👨‍💻 Author

Nihad Idriszade

---

## ⭐ Support

If you find this project useful, consider giving it a star on GitHub!
