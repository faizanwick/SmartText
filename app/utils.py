import re

def clean_text(text: str) -> str:
    """
    Clean the input text by removing unwanted characters and extra spaces.
    """

    text = text.replace("\n", " ").strip()

    text = re.sub(r'\s+', ' ', text)

    text = re.sub(r'[^a-zA-Z0-9,.!?;: ]+', '', text)
    return text
