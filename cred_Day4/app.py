import os
import csv
import requests
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI()

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}


@app.get("/")
def home():
    return {"message": "Document Classification API is running!"}


@app.get("/classify")
def classify_documents():

    folder_path = "documents"
    results = []

    for file_name in os.listdir(folder_path):

        if file_name.endswith(".txt"):

            file_path = os.path.join(folder_path, file_name)

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            prompt = f"""
Classify the following document into ONE category.

Categories:
- Resume
- Invoice
- Meeting Notes
- General

Document:
{content}

Return only the category name.
"""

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
                json=payload
            )

            result = response.json()

            tag = result["choices"][0]["message"]["content"].strip()

            results.append({
                "File Name": file_name,
                "Tag": tag
            })

    with open("classified_documents.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=["File Name", "Tag"])

        writer.writeheader()
        writer.writerows(results)

    return results