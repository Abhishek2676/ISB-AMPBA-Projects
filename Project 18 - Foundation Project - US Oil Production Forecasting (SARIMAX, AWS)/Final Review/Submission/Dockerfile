# Use official Python image
FROM python:3.10

# Set working directory
WORKDIR /app

# Copy requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the files
COPY . .

# Expose Flask's default port
EXPOSE 5000

# Run the API server
CMD ["python", "app.py"]