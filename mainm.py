from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API Key
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()

# Load SHL Assessment CSV
df = pd.read_csv("shl_assessments.csv")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "SHL Assessment Recommendation API Running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):

    prompt = f"""
You are an SHL Assessment Recommendation Assistant.

Below is the list of SHL assessments:

{df.to_string(index=False)}

User Query:
{request.message}

Recommend the most suitable SHL assessment.

Return:
1. Assessment Name
2. Reason
3. Assessment URL (if available)
"""

    response = model.generate_content(prompt)

    return {
        "reply": response.text,
        "recommendations": [],
        "end_of_conversation": True
    }