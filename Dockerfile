FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY citymind/ ./citymind/
COPY README.md LICENSE ./

ENV PYTHONUNBUFFERED=1

EXPOSE 8000 8501

CMD ["python", "-m", "citymind.pipeline"]
