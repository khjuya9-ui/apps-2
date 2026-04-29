# Base image Python
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements dulu (agar cache efisien)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh project
COPY . .

# Expose port FastAPI
EXPOSE 8000

# Command to run API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]