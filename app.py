from dotenv import load_dotenv
import os

# This looks for the .env file and sets the variables
load_dotenv()


import streamlit as st
import torch
from transformers import pipeline

# Page setup
st.set_page_config(page_title="Text Summarization App", page_icon="📝", layout="centered")

@st.cache_resource
def load_text_summarizer():
    # Detect if a GPU is available
    if torch.cuda.is_available():
        device_type = 0  # 0 represents the first CUDA device
        st.sidebar.success("Running on GPU (CUDA) 🚀")
    else:
        device_type = -1 # -1 represents the CPU
        st.sidebar.info("Running on CPU 🐢")

    return pipeline("summarization", model="facebook/bart-large-cnn", device=device_type)

summarizer = load_text_summarizer()

# Header section of the page (Using markdown format)
st.title("📝 Text Summarization App")
st.caption("Enter a long piece of text, and the app will generate a concise summary for you!")

# Layout: Two columns - one for input and one for output
left_col, right_col = st.columns(2, gap="large")

with left_col:
    st.subheader("Input Text")
    user_input = st.text_area("Enter your long text here:", height=350, placeholder="Type or paste your text here...")

with right_col:
    st.subheader("Summary")
    if user_input.strip():
        with st.status("Generating summary...") as status:
            summary = summarizer(user_input, max_length=100, min_length=30, do_sample=False)
            status.update(label="Summary generated!", state="complete", expanded=False)

        # Use an expander to show the summary in a collapsible section
        st.info(summary[0]['summary_text'], icon="✅")
    else:
        st.error("Please enter some text to summarize.", icon="⚠️")

# Footer section
st.divider()
st.write("Built with Streamlit and Hugging Face Transformers")