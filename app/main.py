from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from fastapi.responses import JSONResponse
from app.summarizer import summarize, summarize_multiple
from app.utils import clean_text

app = FastAPI(title="SmartText Summarization API")


class SingleTextRequest(BaseModel):
    text: str
    max_length: int = 150
    min_length: int = 50

class MultiTextRequest(BaseModel):
    texts: List[str]
    max_length: int = 150
    min_length: int = 50

class RawTextRequest(BaseModel):
    text: str
    max_length: int = 150
    min_length: int = 50


@app.get("/")
def root():
    return {"message": "SmartText Summarization API is running."}


@app.post("/summarize/single/")
def summarize_single(request: SingleTextRequest):
    cleaned_text = clean_text(request.text)
    summary = summarize(
        text=cleaned_text,
        max_length=request.max_length,
        min_length=request.min_length
    )
    return {"summary": summary}


@app.post("/summarize/multiple/")
def summarize_multi(request: MultiTextRequest):
    cleaned_texts = [clean_text(t) for t in request.texts]
    summary = summarize_multiple(
        texts=cleaned_texts,
        max_length=request.max_length,
        min_length=request.min_length
    )
    return {"summary": summary}


@app.post("/summarize/raw-json/")
def summarize_raw_json(request: RawTextRequest):
    """
    Accepts text in JSON format (multi-line allowed), cleans it,
    then summarizes safely.
    """
    cleaned_text = clean_text(request.text)
    summary = summarize(
        text=cleaned_text,
        max_length=request.max_length,
        min_length=request.min_length
    )
    return JSONResponse(content={"summary": summary})
