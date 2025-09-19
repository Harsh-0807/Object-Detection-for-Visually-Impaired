from gtts import gTTS
from io import BytesIO


def speak(text: str) -> bytes:
    if not text:
        return b""
    buf = BytesIO()
    tts = gTTS(text=text, lang='en')
    tts.write_to_fp(buf)
    return buf.getvalue()