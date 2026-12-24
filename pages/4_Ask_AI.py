import streamlit as st
from app_model.ai import ask_ai
from app_model.db import connect_database
from app_model.records import RecordStore
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()

st.title("Ask AI about your data")

api_key = st.secrets.get("AI_API_KEY")

if not api_key:
    st.info("The AI key has not been configured.")
    st.stop()

conn = connect_database()
df = RecordStore(conn).get_all()
conn.close()

if df.empty:
    st.info("There is no data yet.")
    st.stop()

if "chat" not in st.session_state:
    st.session_state.chat = []

for message in st.session_state.chat:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if question := st.chat_input("Ask a question about the data"):
    history = list(st.session_state.chat)

    st.session_state.chat.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        answer = ask_ai(question, df, api_key, history)
        st.write(answer)

    st.session_state.chat.append(
        {"role": "assistant", "content": answer}
    )