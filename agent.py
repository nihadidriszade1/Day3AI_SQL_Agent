from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
import os
import sqlite3

DB_PATH = "database.db"

def init_db():
    if not os.path.exists(DB_PATH) or os.path.getsize(DB_PATH) == 0:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT,
                price REAL,
                stock INTEGER
            )
        """)
        products = [
            ('iPhone 15', 'Elektronika', 1500, 10),
            ('Samsung Galaxy S24', 'Elektronika', 1300, 15),
            ('MacBook Air M3', 'Kompyuter', 2200, 5),
            ('Nike Air Max', 'Geyim', 120, 50),
            ('Adidas Ultraboost', 'Geyim', 140, 30)
        ]
        cursor.executemany("INSERT INTO products (name, category, price, stock) VALUES (?, ?, ?, ?)", products)
        conn.commit()
        conn.close()

def ask_agent(question, api_key, db_path):
    # LLM initialization with user-provided API KEY
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        groq_api_key=api_key
    )
    
    # Database connect
    db = SQLDatabase.from_uri(f"sqlite:///{db_path}")
    
    # Agent create
    agent_executor = create_sql_agent(
        llm=llm,
        db=db,
        verbose=True
    )
    
    return agent_executor.run(question)