import streamlit as st
from agent import ask_agent, init_db
import os

# Page Configuration
st.set_page_config(
    page_title="AI SQL Agent - Pro",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stTextInput > div > div > input {
        background-color: #262730;
        color: white;
        border-radius: 10px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar for Settings
with st.sidebar:
    st.image("https://img.icons8.com/color/512/robot-3.png", width=100)
    st.title("Parametrlər")
    user_api_key = st.text_input("Groq API Key daxil edin:", type="password")
    
    st.divider()
    st.subheader("Baza yüklə")
    uploaded_file = st.file_uploader("SQLite (.db) faylı yükləyin", type=["db"])
    
    if uploaded_file:
        st.success("Fayl yükləndi!")
        db_path = f"uploaded_{uploaded_file.name}"
        with open(db_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
    else:
        st.info("Fayl yükləməsəniz, demo baza istifadə olunacaq.")
        db_path = "database.db"
        init_db() # Ensure demo db exists

# Main Header
st.title("🤖 AI SQL Agent")
st.subheader("İstənilən SQLite bazasını yükləyin və sual verin")

# User Input
user_input = st.text_input("Sualınızı yazın:", placeholder="Məsələn: Bu bazada neçə cədvəl var?")

if st.button("Analiz Et"):
    if not user_api_key:
        st.warning("Lütfən əvvəlcə sol paneldə Groq API Key daxil edin!")
    elif not user_input:
        st.error("Sual yazılmayıb!")
    else:
        with st.spinner("Süni İntellekt bazanı analiz edir..."):
            try:
                response = ask_agent(user_input, user_api_key, db_path)
                st.success("Nəticə:")
                st.write(response)
            except Exception as e:
                st.error(f"Xəta baş verdi: {str(e)}")