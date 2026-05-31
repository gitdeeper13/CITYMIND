#!/bin/bash
# CITYMIND Validation Script

echo "=========================================="
echo "🔬 CITYMIND Validation Suite"
echo "=========================================="

echo ""
echo "=== Unit Tests ==="
pytest tests/ -v

echo ""
echo "=== Model Validation ==="
python tests/test_simple.py

echo ""
echo "=========================================="
echo "✅ Validation complete!"
echo "=========================================="
