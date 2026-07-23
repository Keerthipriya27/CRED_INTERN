# Day 4 – Automated Document Classification API

## Objective

Develop an automation script that reads multiple text files from a folder, classifies each document using the Groq LLM API, stores the classification results in a CSV file, and exposes the functionality through a FastAPI endpoint.

---

## Features

- Reads multiple `.txt` files from a folder
- Classifies documents using the Groq LLM API
- Supports the following categories:
  - Resume
  - Invoice
  - Meeting Notes
  - General
- Stores classification results in a CSV file
- Exposes a REST API using FastAPI
- Returns classification results in JSON format

---

## Project Structure

```
cred_Day4/
│
├── documents/
│   ├── resume.txt
│   ├── invoice.txt
│   └── meeting.txt
│
├── classified_documents.csv
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Technologies Used

- Python
- FastAPI
- Requests
- Groq LLM API
- Python-dotenv
- CSV
- Uvicorn

---

## API Endpoints

### Home

```
GET /
```

Returns the API status.

### Classify Documents

```
GET /classify
```

Reads all text files from the `documents` folder, classifies each document using the Groq LLM API, saves the results into `classified_documents.csv`, and returns the output in JSON format.

---

## Sample Output

| File Name | Tag |
|-----------|---------------|
| resume.txt | Resume |
| invoice.txt | Invoice |
| meeting.txt | Meeting Notes |

---

## How to Run

1. Clone the repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Add your Groq API key in the `.env` file:

```env
GROQ_API_KEY=your_api_key
```

4. Start the FastAPI server:

```bash
uvicorn app:app --reload
```

5. Open the browser:

```
http://127.0.0.1:8000/classify
```

---

## Learning Outcomes

- Automated document processing using Python
- Integrated the Groq LLM API for document classification
- Worked with FastAPI to build REST APIs
- Processed multiple files automatically from a directory
- Generated structured CSV reports

---

## Additional Enhancements

### 1. REST API Integration

Converted the document classification script into a FastAPI application, allowing users to classify documents through HTTP endpoints and receive results in JSON format.

### 2. Automated CSV Report Generation

Implemented automatic CSV generation to store classified document details for reporting and future reference.

---

## Repository

**GitHub:**  
https://github.com/Keerthipriya27/CRED_INTERN
