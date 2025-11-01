# Simple SHA-256 Miner (Streamlit)

This is a small interactive demo that simulates a Bitcoin-like proof-of-work miner using SHA-256.
The app lets you enter block number, transactions, previous hash, and difficulty (number of leading zeros),
then attempts to find a nonce such that the SHA-256 hash of the block data starts with the requested zeros.

## Files
- `app.py` - Streamlit application (web UI)
- `miner.py` - Mining logic (SHA-256 + nonce search)
- `requirements.txt` - Python packages required

## Run locally
1. Create a Python environment (recommended):
   ```
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows
   ```
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Run Streamlit:
   ```
   streamlit run app.py
   ```
   This will open a local web page (usually at http://localhost:8501).

## Notes & Warnings
- Difficulty controls how many leading zeros are required. Higher difficulty dramatically increases runtime.
- The demo runs on the machine executing Streamlit. For high difficulty it may run for a long time or appear unresponsive.
- This is a learning/demo project and **not** a production-ready miner.

## Uploading to GitHub (step-by-step)
1. Create a new repository on GitHub (e.g., `sha256-miner-demo`).
2. On your local machine:
   ```
   git init
   git add .
   git commit -m "Initial commit - SHA256 miner demo"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```
   Replace `YOUR_USERNAME` and `YOUR_REPO` with your GitHub username and repository name.
3. Alternatively, upload the zip file directly via the GitHub web UI by creating a new repo and dragging the files into the file upload area.