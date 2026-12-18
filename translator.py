"""Translation + text-to-speech helpers (deep-translator wraps Google Translate, no API key needed)."""
from io import BytesIO

import requests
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
    tgt = LANGUAGES[target]
    # Try each service in turn: the free ones can refuse requests from shared cloud servers
    for service in (_google, _google_backup, _mymemory):
        try:
            result = service(text, src, tgt)
            if result:
                return result
        except Exception as e:
            print(f"{service.__name__} failed: {e}")
    raise RuntimeError("All translation services are busy. Wait a minute and try again.")


def _google(text, src, tgt):
    return GoogleTranslator(source=src, target=tgt).translate(text)


def _google_backup(text, src, tgt):
    r = requests.get("https://translate.googleapis.com/translate_a/single",
                     params={"client": "gtx", "sl": src, "tl": tgt, "dt": "t", "q": text}, timeout=10)
    r.raise_for_status()
    return "".join(part[0] for part in r.json()[0] if part[0])


def _mymemory(text, src, tgt):
    if len(text.encode("utf-8")) > 500:
        raise ValueError("MyMemory accepts only short texts")
    src = "Autodetect" if src == "auto" else src
    r = requests.get("https://api.mymemory.translated.net/get",
                     params={"q": text, "langpair": f"{src}|{tgt}"}, timeout=10)
    r.raise_for_status()
    data = r.json()
    if int(data["responseStatus"]) != 200:
        raise RuntimeError(data.get("responseDetails"))
    return data["responseData"]["translatedText"]


def speakable(language_name: str) -> bool:
    code = LANGUAGES[language_name]
    return code in _TTS or code.split("-")[0] in _TTS


def speak(text: str, language_name: str) -> bytes:
    code = LANGUAGES[language_name]
    code = code if code in _TTS else code.split("-")[0]
    buf = BytesIO()
    gTTS(text=text, lang=code).write_to_fp(buf)
    return buf.getvalue()
