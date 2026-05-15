# AI Text Summarizer

A simple web app using Python on both frontend and backend.

## Features

- Flask backend serving a summarization API
- PyScript frontend running Python in the browser
- Extractive summary algorithm with sentence scoring

## Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python backend/main.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Notes

- The backend serves the frontend HTML directly, so the page and API share the same origin.
- You can improve the summarization logic by replacing `backend/summarizer.py` with a transformer model or external AI service later.
