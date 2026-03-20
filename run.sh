#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# run.sh — Launch the Vertical Market Intelligence Scanner Streamlit app.
#
# This script activates a virtual environment (creating one if needed),
# installs dependencies, and starts the Streamlit server.
#
# Usage:
#   chmod +x run.sh
#   ./run.sh
# ---------------------------------------------------------------------------

set -euo pipefail

# Resolve the directory this script lives in, regardless of where it's called from
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Create a virtual environment if one doesn't already exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate the virtual environment
source venv/bin/activate

# Install dependencies from requirements.txt
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Launch the Streamlit app on the default port (8501)
echo "Starting Vertical Market Intelligence Scanner..."
streamlit run app.py
