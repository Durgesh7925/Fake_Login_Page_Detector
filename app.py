import streamlit as st
from src.predict import predict_url

st.set_page_config(page_title="Fake Login Page Detector")

st.title("🔐 Fake Login Page Detector")
st.write("Enter a website URL to check whether it is Legit or Phishing")

url = st.text_input("Website URL")

if st.button("Check Website"):
    if url.strip() == "":
        st.warning("Please enter a URL")
    else:
        result = predict_url(url)
        st.success(result)
