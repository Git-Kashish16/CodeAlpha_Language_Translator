"""Translation + text-to-speech helpers (deep-translator wraps Google Translate, no API key needed)."""
from io import BytesIO

from deep_translator import GoogleTranslator
from gtts import gTTS
from gtts.lang import tts_langs

# {"english": "en", "hindi": "hi", ...}
LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)
_TTS = tts_langs()  # languages gTTS can speak


def language_names():
    return sorted(LANGUAGES.keys())


def translate(text: str, source: str = "auto", target: str = "hindi") -> str:
    """source: 'auto' or a language name; target: a language name."""
    text = text.strip()
    if not text:
        raise ValueError("Please enter some text to translate.")
    src = "auto" if source == "auto" else LANGUAGES[source]
    return GoogleTranslator(source=src, target=LANGUAGES[target]).translate(text)


def speakable(language_name: str) -> bool:
    code = LANGUAGES[language_name]
    return code in _TTS or code.split("-")[0] in _TTS


def speak(text: str, language_name: str) -> bytes:
    code = LANGUAGES[language_name]
    code = code if code in _TTS else code.split("-")[0]
    buf = BytesIO()
    gTTS(text=text, lang=code).write_to_fp(buf)
    return buf.getvalue()
