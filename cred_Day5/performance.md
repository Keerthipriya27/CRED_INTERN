# Performance Note

The application processes text documents sequentially.

Average API response time is approximately 2–4 seconds per document depending on network latency and LLM response time.

A 2-second delay is introduced between requests to avoid rate limiting.

Retry logic ensures failed requests are automatically retried up to three times, improving reliability.

The FastAPI server remains responsive while processing requests and exposes a health endpoint for monitoring service availability.