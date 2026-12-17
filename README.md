# CodeAlpha_Language_Translator

A language translation web app built for the **CodeAlpha AI Internship (Task 1)**.

## Features
- Enter text and choose source (or auto-detect) and target languages
- Translation through Google Translate using the `deep-translator` library (no API key needed)
- Clear output display with a built-in **copy** button
- **Text-to-speech** playback of the translation (gTTS)
- Swap-languages button, character counter, and error handling

## How it works
1. `translator.py` wraps the translation API (`GoogleTranslator`) and gTTS.
2. `app.py` is the Streamlit UI: it sends the input text to the API, receives the translated response, and displays it.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy free
Push to GitHub, then create an app on [Streamlit Community Cloud](https://streamlit.io/cloud) with `app.py` as the main file.

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit UI |
| `translator.py` | Translation + text-to-speech functions |
| `requirements.txt` | Dependencies |
