import streamlit as st
import requests

st.set_page_config(page_title="Ask SCIP (Sandbox)", layout="centered")
st.title("Ask SCIP (Sandbox)")

q = st.text_input("Ask a question", "Explain DIV for Product A in EU last month")
product = st.text_input("Product", "Product A")
region = st.text_input("Region", "EU")

if st.button("Ask"):
    payload = {"question": q, "scope": {"product": product, "region": region}}
    try:
        resp = requests.post("http://localhost:8000/ask", json=payload, timeout=30)
        data = resp.json()
        st.markdown(data.get("answer", ""))
        st.write("**Sources**", data.get("sources", []))
        st.write("**Data preview**")
        st.dataframe(data.get("data_preview", []))
    except Exception as e:
        st.error(f"Error: {e}")
