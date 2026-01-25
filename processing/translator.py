import requests
import re

def translate_text(text, language):
    codes = {
        "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
        "Malayalam": "ml", "Kannada": "kn", "Marathi": "mr"
    }

    if language == "English" or language not in codes:
        return text

    # Split text into sentences using full stops so we don't hit the character limit
    sentences = re.split(r'(?<=[.!?]) +', text)
    translated_sentences = []

    for sentence in sentences:
        url = "https://translate.googleapis.com/translate_a/single"
        params = {
            "client": "gtx",
            "sl": "en",
            "tl": codes[language],
            "dt": "t",
            "q": sentence
        }

        try:
            response = requests.get(url, params=params, timeout=5)
            if response.status_code == 200:
                # Append the translated sentence
                translated_sentences.append(response.json()[0][0][0])
            else:
                translated_sentences.append(sentence)
        except:
            translated_sentences.append(sentence)

    # Join the translated pieces back into one full paragraph
    return " ".join(translated_sentences)