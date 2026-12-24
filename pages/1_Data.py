import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    RecordStore,
    get_all_records,
    get_columns,
    search_records,
)
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()
store = RecordStore(conn)
try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in Terminal first.")
    st.stop()

left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_column, search_text)

if df.empty:
    st.info("No rows match your search.")
    conn.close()
    st.stop()

sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {store.count()} rows")
st.dataframe(df, hide_index=True)
conn.close()
