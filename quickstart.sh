#!/bin/bash
# 🚀 Quick Start Script for Adya AI Agent Demo
# Run this script to set up and start the application

set -e

echo "════════════════════════════════════════════════════════"
echo "🤖 Adya AI - Agent Evaluation Workbench"
echo "════════════════════════════════════════════════════════"
echo ""

# Check Python
echo "✓ Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.9+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "  Python version: $PYTHON_VERSION"

# Create virtual environment if not exists
if [ ! -d "venv" ]; then
    echo ""
    echo "✓ Creating virtual environment..."
    python3 -m venv venv
    echo "  Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "✓ Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "✓ Installing dependencies..."
pip install -q -r requirements.txt
echo "  Dependencies installed"

# Display instructions
echo ""
echo "════════════════════════════════════════════════════════"
echo "✅ Setup Complete!"
echo "════════════════════════════════════════════════════════"
echo ""
echo "📝 NEXT STEPS:"
echo "1. Get a FREE Gemini API key from https://ai.google.dev"
echo "2. Run the application:"
echo ""
echo "   streamlit run app.py"
echo ""
echo "3. Paste your API key in the sidebar"
echo "4. Click 'Generate Sample Data'"
echo "5. Ask a question about the data"
echo "6. View evaluation results"
echo ""
echo "════════════════════════════════════════════════════════"
echo ""
