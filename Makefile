.PHONY: install test lint clean build run dashboard

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

lint:
	flake8 citymind/ tests/

clean:
	rm -rf dist/ build/ *.egg-info

build: clean
	python -m build

run:
	python -m citymind.pipeline

dashboard:
	streamlit run citymind/monitoring/app.py
