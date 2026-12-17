# Base image
FROM python:3.9-slim

# Working directory inside the container
WORKDIR /app

# Install dependencies first so Docker can reuse this layer
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application files
COPY . .

# Streamlit's default port
EXPOSE 8501

# Start the app and listen on all network interfaces
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
