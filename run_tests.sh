#!/bin/bash
# ============================================
# Selenium Test Execution Script (Linux/Mac)
# ============================================

echo "=========================================="
echo "  Selenium Login Automation Framework"
echo "  Test Execution Started"
echo "=========================================="
echo ""

# Create reports directory if it doesn't exist
mkdir -p reports

# Activate virtual environment if exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt --quiet

echo ""
echo "Running tests..."
echo ""

# Run pytest with HTML report
pytest tests/ \
    --html=reports/test_report.html \
    --self-contained-html \
    -v \
    --tb=short

# Check exit code
if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "  ✅ All Tests Passed!"
    echo "=========================================="
else
    echo ""
    echo "=========================================="
    echo "  ❌ Some Tests Failed"
    echo "=========================================="
fi

echo ""
echo "📊 Test report generated: reports/test_report.html"
echo ""
