import streamlit as st
import requests
from huggingface_hub import InferenceClient

st.set_page_config(page_title="ZeroInvestAI", page_icon="🤖", layout="wide")
st.title("🤖 ZeroInvestAI — Free AI Tools (Zero Investment)")
st.caption("Build with me — no code, no money, no paid APIs")

# Free Hugging Face token (get one in 10 seconds)
hf_token = st.text_input("Hugging Face Token (free signup)", type="password", help="Go to huggingface.co/join")

if hf_token:
    client = InferenceClient(token=hf_token)
    tool = st.selectbox("Choose a free AI tool", 
                        ["Business Idea Generator", "Code Generator", "Social Post Generator", "Resume Optimizer", "YouTube Script Creator"])
    
    input_text = st.text_area("Enter your idea or details", height=150)
    
    if st.button("🚀 Generate with AI", type="primary"):
        with st.spinner("Generating with open-source AI..."):
            prompt = f"Generate a creative {tool.lower()}: {input_text}"
            response = client.text_generation(prompt, model="gpt2")  # Free open model
            st.success("✅ Done!")
            st.write(response)
else:
    st.info("💡 Get a free Hugging Face token in 10 seconds: huggingface.co/join")

st.divider()
st.write("**How it works**")
st.write("1. Create free GitHub account\n2. Create repo\n3. Add these 3 files\n4. Run locally or deploy free on Streamlit Cloud")
