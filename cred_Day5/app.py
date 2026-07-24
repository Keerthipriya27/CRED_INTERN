import os
import csv
import time
import logging
import requests

from dotenv import load_dotenv
from fastapi import FastAPI
from tenacity import retry, stop_after_attempt, wait_fixed

load_dotenv()

app = FastAPI()

logging.basicConfig(
    filename="classification.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s"
)

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}


@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def classify_document(prompt):

    print("Calling Groq API...")

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=10
    )

    response.raise_for_status()

    return response.json()


@app.get("/")
def home():
    return {"message": "Document Classification API"}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "Document Classification API"
    }


@app.get("/classify")
def classify():

    folder = "documents"

    results = []

    for file in os.listdir(folder):

        if file.endswith(".txt"):

            path = os.path.join(folder, file)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            prompt = f"""
Classify this document into ONLY one category.

Categories:
Resume
Invoice
Meeting Notes
General

Document:
{text}

Return only the category.
"""

            result = classify_document(prompt)

            tag = result["choices"][0]["message"]["content"].strip()

            logging.info(f"{file} -> {tag}")

            print(file, "->", tag)

            results.append([file, tag])

            time.sleep(2)

    with open(
        "classified_documents.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(["File Name", "Tag"])

        writer.writerows(results)

    return {
        "status": "completed",
        "documents_processed": len(results),
        "results": results
    }