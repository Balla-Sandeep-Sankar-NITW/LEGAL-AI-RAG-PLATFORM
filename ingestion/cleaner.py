import re

def clean_text(text):
    """
    Clean legal text for processing.
    """
    text = text.replace("\n", " ")
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'Page\s+\d+', '', text)
    return text.strip()
