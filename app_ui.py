import streamlit as st
import requests

# Page configuration
st.set_page_config(page_title="Cyber-Safety Email Guard", page_icon="🛡️", layout="centered")

st.title("🛡️ AI-Powered Phishing Detection Engine")
st.write("Paste the email text below to analyze if it's Safe, Spam, or a Phishing attempt.")

# Input text area for email content
email_input = st.text_area("Email Content:", height=200, placeholder="Paste email headers and body here...")

# Settings sidebar
st.sidebar.header("Configuration")
max_tokens = st.sidebar.slider("Max Response Tokens", min_value=50, max_value=512, value=128)

if st.button("Analyze Email", type="primary"):
    if not email_input.strip():
        st.warning("Please paste some text first!")
    else:
        with st.spinner("Analyzing email patterns with Gemini Cloud..."):
            try:
                # FastAPI Backend URL (Make sure your FastAPI is running!)
                backend_url = "http://127.0.0.1:8000/generate"
                
                payload = {
                    "prompt": email_input,
                    "max_tokens": max_tokens
                }
                
                # Sending request to FastAPI
                response = requests.post(backend_url, json=payload)
                
                if response.status_code == 200:
                    api_result = response.json()
                    analysis_text = api_result.get("result", "")
                    
                    st.success("Analysis Complete!")
                    st.subheader("Shield Report:")
                    
                    # Display the AI response nicely
                    st.info(analysis_text)
                    st.caption(f"Tokens Used: {api_result.get('token_usage', 0)}")
                else:
                    st.error(f"Backend Error: {response.text}")
                    
            except Exception as e:
                st.error(f"Could not connect to FastAPI Backend. Is it running? (Error: {e})")