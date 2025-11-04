import re

def clean_text(text):
    """Remove unwanted symbols and normalize text."""
    return re.sub(r"[^a-zA-Z0-9\s]", "", text).strip().lower()