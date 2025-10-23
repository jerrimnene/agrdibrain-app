import streamlit as st
import requests

st.set_page_config(page_title="AgriBrain Zimbabwe", page_icon="🌾", layout="wide")
st.title("🌾 AgriBrain Zimbabwe – National AI Factory")

query = st.text_input("Ask Dr. AgriBrain:")
if st.button("Ask"):
    response = requests.post("http://127.0.0.1:8000/query", json={"query": query})
    data = response.json()
    st.markdown("### 🧠 Answer")
    st.write(data.get("answer"))
    st.markdown("### 📚 Sources")
    for src in data.get("sources", []):
        st.write(f"- {src}")
