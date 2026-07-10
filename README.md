# AI-Powered Phishing Detection & Analysis Engine

This project is an AI-powered phishing detection and analysis engine built with Gemini. It includes a core data and machine learning workflow that analyzes email content and identifies likely phishing threats.

## Files

- `main.py` - Application entry point.
- `ml_engine.py` - Machine learning model and analysis logic.
- `app_ui.py` - User interface for interacting with the system.
- `schemas.py` - Data schema definitions.

## Setup

1. Create or activate the Python virtual environment.
2. Install dependencies from `requirements.txt` if available.
3. Start the FastAPI backend:
   - `uvicorn main:app --reload --host 127.0.0.1 --port 8000`
4. Start the Streamlit UI in a second terminal:
   - `streamlit run app_ui.py`

## Notes

- Make sure to keep `.env` values secure and out of source control.
- This repository uses a local `.venv` folder for virtual environment isolation.
