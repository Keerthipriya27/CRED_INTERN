# AI & Automation Internship – Day 5

## Task

Enhanced the AI-powered document classification application by implementing retry logic, logging, and FastAPI integration. Containerized the application using Docker, added a health-check endpoint, tested malformed inputs, and documented basic performance observations for deployment readiness.

---


## Features

- Built a FastAPI-based Document Classification API
- Implemented document classification using the Groq LLM API
- Added retry logic using Tenacity
- Implemented rate-limit handling between API requests
- Generated structured CSV classification reports
- Logged classification activity to a log file
- Added a health-check API endpoint
- Containerized the application using Docker
- Performed malformed input testing
- Documented basic performance observations

---

## Tech Stack

- Python
- FastAPI
- Groq API
- Requests
- Tenacity
- Docker
- Pandas
- Python-dotenv
- VS Code
- Git
- GitHub

---

## Repository Files

- `app.py`
- `classify.py`
- `Dockerfile`
- `docker-compose.yml`
- `requirements.txt`
- `documents/`
- `classified_documents.csv`
- `classification.log`
- `performance.md`
- `README.md`

---

## Report

Day 5 Report:  
**https://docs.google.com/document/d/1NqN2cSiInvI7NeT0sgFZTAqvGX4WGuuOI8hB54hSieE/edit?usp=sharing**

---

## Additional Enhancements

- Implemented automatic retry logic using Tenacity
- Added request logging for document classification
- Generated CSV reports automatically
- Added REST API endpoints using FastAPI
- Implemented `/health` endpoint for service monitoring
- Containerized the application with Docker
- Tested malformed document inputs
- Documented application performance and deployment notes

---

## Outcome

Successfully developed a production-ready AI document classification system capable of classifying text documents using an LLM API, generating CSV reports, exposing REST API endpoints through FastAPI, implementing retry logic and logging, handling malformed inputs, and packaging the complete application using Docker.
