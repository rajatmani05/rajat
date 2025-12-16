FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install
COPY requirements.txt ./
RUN pip install -r requirements.txt

# Copy all backend files, including generate_data.py
COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
