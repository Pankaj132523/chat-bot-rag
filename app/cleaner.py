import re

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)  # Collapse whitespace
    text = re.sub(r'[^\w\s.,;:!?\-\(\)\[\]"\']', '', text)  # Remove special chars except basic punctuation
    text = re.sub(r'\n+', '\n', text)  # Normalize newlines
    return text.strip()
