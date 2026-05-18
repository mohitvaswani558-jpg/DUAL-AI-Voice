# DualVoice AI

DualVoice AI is a professional bilingual voice assistant web app built with Python and Streamlit. It listens to voice input, understands Hindi and English, and returns intelligent text and audio responses using Google Gemini API.

## Features

- Voice input using local microphone
- Speech-to-text for Hindi, English, and mixed language support
- Gemini API-powered AI brain
- Polite, professional, human-like responses
- Text-to-speech voice replies with automatic playback
- Clean modern Streamlit interface with dark/light styling
- Conversation history with timestamps
- Downloadable chat transcript
- Sidebar controls for language selection and chat clearing

## Project structure

- `app.py` — Streamlit application
- `requirements.txt` — Python dependencies
- `.env.example` — API key template
- `README.md` — project documentation
- `utils/speech_to_text.py` — microphone transcription logic
- `utils/text_to_speech.py` — text-to-speech audio generation
- `utils/gemini_response.py` — Gemini API integration
- `utils/language_manager.py` — language configuration utilities
- `assets/style.css` — custom UI styling

## Installation

1. Create a Python virtual environment:

```bash
python -m venv venv
```

2. Activate the virtual environment:

- Windows PowerShell:
```powershell
venv\Scripts\Activate.ps1
```
- Command Prompt:
```cmd
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and add your Gemini API key:

```bash
copy .env.example .env
```

Then edit `.env` and add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

## Run the app

```bash
streamlit run app.py
```

## Gemini API key setup

1. Create or retrieve your Gemini API key from the Google Cloud console or Gemini credentials page.
2. Add the key to your `.env` file as shown in `.env.example`.
3. Restart Streamlit after updating the key.

## Deployment on Streamlit Cloud

1. Push the repository to GitHub.
2. Log in to Streamlit Cloud.
3. Create a new app and connect to your GitHub repository.
4. Set the environment variable `GEMINI_API_KEY` in the Streamlit Cloud app settings.
5. Deploy the app.

> Note: Local microphone access works best when running the app on your machine. Remote deployments may require additional browser-based microphone permissions or custom audio recording components.
