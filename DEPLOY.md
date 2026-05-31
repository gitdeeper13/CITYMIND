# CITYMIND Deployment Guide

## Local Deployment

```bash
# Clone repository
git clone https://github.com/gitdeeper13/CITYMIND.git
cd CITYMIND

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Run pipeline
python -m citymind.pipeline

# Launch dashboard
streamlit run citymind/monitoring/app.py
```

Docker Deployment

```bash
docker build -t citymind:latest .
docker run -p 8000:8000 -p 8501:8501 citymind:latest
```

PyPI Package

```bash
pip install citymind-engine
```

