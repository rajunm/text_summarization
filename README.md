# 📝 AI Text Summarizer with BART & Streamlit

A high-performance, local text summarization web application built with **Python**, **Streamlit**, and **Hugging Face Transformers**. This tool uses the `facebook/bart-large-cnn` model to generate abstractive summaries of long-form text.

---

## ✨ Features
* **Abstractive Summarization:** Uses a pretrained BART model to rewrite and condense text naturally rather than just cutting sentences.
* **Interactive UI:** Adjust summary detail levels (Brief, Balanced, Detailed) via a native Streamlit slider.

---

## 🛠️ Project Structure
```text
summarizer-app/
├── tests/              # Unit tests for summarization logic
│   └── test_app.py        # Tests for summarization model
├── app.py              # Main Streamlit application & Logic
├── .env                # Private Environment variables (Cache paths)
├── .gitignore          # Files to exclude from Git (venv, cache, etc.)
├── requirements.txt    # Pinned library versions for stability
└── README.md           # Project documentation
```

## 🚀 Getting Started
1. **Clone the Repository:**
   ```bash
   git clone https://github.com/rajunm/text_summarisation.git

2. **Create a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   #### Install packages
   pip install -r requirements.txt

   #### Set environment variables for Hugging Face in your .env file
   HF_HOME = '[project_root_dir]/hf_cache/'  # project_root_dir such as D:/my_projects/text_summarization
   TRANSFORMERS_CACHE = '[project_root_dir]/hf_cache/' # Backup for older versions

3. **Run the Application:**
   ```bash
   streamlit run app.py

4. **Run Tests:**
   ```bash
   pytest
