
FROM python:3.13-slim

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the API and trained model
COPY api/ ./api/
COPY models/ ./models/

# Create a non-root application user
RUN useradd --create-home appuser && \
    chown -R appuser:appuser /app

USER appuser

# Default application port
EXPOSE 8000

# Use the hosting platform's PORT, falling back to 8000 locally
CMD ["sh", "-c", "uvicorn api.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
