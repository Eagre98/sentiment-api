# Sentiment Analysis API

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-green)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-orange)
![Status](https://img.shields.io/badge/Status-Live-brightgreen)

## Live API
https://eagre-sentiment-api.hf.space
Docs: https://eagre-sentiment-api.hf.space/docs

## What this project is
A REST API that analyzes sentiment of any text using a
pretrained BERT transformer model. Returns POSITIVE or NEGATIVE
with a confidence score. Deployed on Hugging Face Spaces.

## Example
Send a POST request to /predict:
{"text": "This is absolutely amazing!"}

Response:
{"text": "This is absolutely amazing!",
 "sentiment": "POSITIVE",
 "confidence": 0.9999}

## How it works
1. Load DistilBERT model pretrained on SST-2 movie reviews
2. Wrap it in a FastAPI endpoint
3. Deploy via Docker on Hugging Face Spaces

## What I learned
- Hugging Face Transformers — loading pretrained BERT models
- FastAPI — building production REST API endpoints
- Docker — containerizing ML applications
- Hugging Face Spaces — deploying AI models to the cloud
- How transformers understand language context

## Tools used
| Tool | Purpose |
|------|---------|
| Python | Main language |
| Hugging Face Transformers | BERT sentiment model |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Docker | Containerization |
| Hugging Face Spaces | Cloud deployment |

## Model
DistilBERT base uncased fine-tuned on SST-2
67M parameters — optimized BERT for sentiment classification

## How to run locally
pip install fastapi uvicorn transformers torch
uvicorn main:app --reload
