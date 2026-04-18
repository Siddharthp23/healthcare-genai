import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/generate"

st.title("🩺 Healthcare GenAI Assistant ")

input_text = st.text_area("Enter Patient Notes")

doc_type = st.selectbox(
    "Select Document Type",
    ["Patient Summary", "Discharge Summary", "SOAP Notes"]
)

if st.button("Generate"):
    with st.spinner("Generating..."):
        res = requests.post(API_URL, json={
            "input_text": input_text,
            "document_type": doc_type
        })

        if res.status_code == 200:
            st.success("Done ✅")
            st.write(res.json()["result"])
        else:
            st.error("Error ❌")