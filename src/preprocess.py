import re

def clean_text(text):
    """
    Convert text to lowercase and remove punctuation.
    """
    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    text = re.sub(r'\s+', ' ', text).strip()

    return text


def tokenize(text):
    """
    Split text into words.
    """
    return text.split()