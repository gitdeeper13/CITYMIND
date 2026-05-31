#!/bin/bash
# CITYMIND Test Runner

echo "=========================================="
echo "🧪 Running CITYMIND tests..."
echo "=========================================="

pytest tests/ -v --cov=citymind --cov-report=term --cov-report=html

echo ""
echo "=========================================="
echo "✅ Tests complete!"
echo "📊 Coverage report: htmlcov/index.html"
echo "=========================================="
