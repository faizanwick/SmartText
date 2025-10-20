from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from app.utils import clean_text

model_name = "facebook/bart-large-cnn"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def summarize(text: str, max_length: int = 150, min_length: int = 50) -> str:
    """
    Generate a summary for a single text document.
    Cleans the text before summarization.
    """

    text = clean_text(text)

    inputs = tokenizer([text], max_length=1024, return_tensors="pt", truncation=True)
    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=max_length,
        min_length=min_length,
        length_penalty=2.0,
        num_beams=4,
        early_stopping=True
    )
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    return summary

def summarize_multiple(texts: list, max_length: int = 150, min_length: int = 50) -> str:
    """
    Generate a combined summary for multiple text documents.
    Cleans each text before summarization.
    """

    combined_text = " ".join([clean_text(t) for t in texts])
    return summarize(combined_text, max_length=max_length, min_length=min_length)
