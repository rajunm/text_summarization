from dotenv import load_dotenv
import os

# This looks for the .env file and sets the variables
load_dotenv()

import pytest
from app import summarizer


def test_model_loading():
    """Test if the summarization model loads correctly."""
    assert summarizer is not None, "Summarization model failed to load."

def test_summarization_output():
    """Test if the summarization output is generated correctly."""
    test_text = "The quick brown fox jumps over the lazy dog. " * 10
    
    # We use a small max_length for a fast test
    result = summarizer(test_text, max_length=20, min_length=5)
    assert isinstance(result, list), "Summarization output is not a list."
    assert len(result) > 0, "Summarization output is empty."
    assert 'summary_text' in result[0], "Summarization output does not contain 'summary_text'."
