from gtts import gTTS
import io

def text_to_audio(text, lang_code):
    """Converts text to speech and returns an audio buffer"""
    try:
        # Mapping your sidebar names to gTTS language codes
        lang_map = {
            "English": "en",
            "Hindi": "hi",
            "Telugu": "te",
            "Tamil": "ta",
            "Malayalam": "ml",
            "Kannada": "kn",
            "Marathi": "mr"
        }
        code = lang_map.get(lang_code, "en")
        tts = gTTS(text=text, lang=code, slow=False)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp
    except Exception as e:
        return None