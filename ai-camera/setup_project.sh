#!/bin/bash

# === CONFIG ===
PROJECT_DIR="$HOME/ai-camera"
GITHUB_REPO="https://github.com/VedantPawale2007/issuaiml.git"

# === Step 1: Remove old folder if exists ===
if [ -d "$PROJECT_DIR" ]; then
    echo "[INFO] Project folder exists. Deleting..."
    rm -rf "$PROJECT_DIR"
fi

# === Step 2: Clone GitHub repo ===
echo "[INFO] Cloning repository..."
git clone "$GITHUB_REPO" "$PROJECT_DIR"

# === Step 3: Create virtual environment ===
echo "[INFO] Creating Python virtual environment..."
cd "$PROJECT_DIR/ai-camera"
python3 -m venv venv
source venv/bin/activate

# === Step 4: Install dependencies ===
echo "[INFO] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "[INFO] Setup complete! Run with:"
echo "source $PROJECT_DIR/ai-camera/venv/bin/activate && python $PROJECT_DIR/ai-camera/ai_cam_manager.py"
