from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

sentiment_model = pipeline(
    "sentiment-analysis",
    model= "distilbert-base-uncased-finetuned-sst-2-english"
)

class Textinput(BaseModel):
    text: str

@app.get("/")
def home():
    return{
        "message:Sentiment Analysis API",
        "usage: Sent POST request to /predict with JSON body: {text: your text here}"
    }

@app.post("/predict")
def predict(input: Textinput):
    result = sentiment_model(input.text)[0]
    return {
        "text": input.text,
        "sentiment": result["label"],
        "confidence": round(result["score"], 4)
    }