
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app

EXPOSE 8501

ENV API_URL=http://api:8000
CMD ["streamlit", "run", "code/deployment/app/app.py", "--server.address", "0.0.0.0", "--server.port", "8501"]
