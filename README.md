# AI Wonders Chatbot

An interactive command-line chatbot built with Python and the Google Gen AI SDK (`google-genai`), featuring multi-turn conversation memory and automatic model fallback.

## What Was Built

- **Interactive CLI Chat Loop**: Accepts user prompts in the terminal and displays replies from Gemini until `exit` (or `Ctrl+C` / EOF).
- **Conversation Memory**: Tracks alternating `user` and `model` turns in `conversation_history` so follow-up questions keep context, while ensuring failed or empty responses do not corrupt history.
- **Model Fallback & Timeout Handling**: Uses `gemini-2.5-flash` with automatic fallback to `gemini-3.8-flash` on `503` server overload, plus a 30-second request timeout.
- **Safe Configuration**: Loads `GEMINI_API_KEY` from a local `.env` file via `python-dotenv` (excluded from Git via `.gitignore`).

## Project Structure

- `main.py` — Chatbot entry point, conversation loop, and Gemini API integration
- `requirements.txt` — Python dependencies (`google-genai`, `python-dotenv`)
- `.gitignore` — Excludes `.env`, `venv/`, and Python cache files

## Setup & Run

1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Create a `.env` file in this folder with your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
3. Run the chatbot:
   ```powershell
   python main.py
   ```
