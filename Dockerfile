# Use slim Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Upgrade pip
RUN pip install --upgrade pip

# Copy only requirements first for caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

# (Optional) Set environment variable for production
# ENV PYTHONUNBUFFERED=1

# Run the app
CMD ["python", "app.py"]
