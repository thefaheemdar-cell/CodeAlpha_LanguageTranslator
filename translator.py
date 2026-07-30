from deep_translator import GoogleTranslator


class TranslatorEngine:

    def __init__(self):

        self.languages = {
            "Auto Detect": "auto",
            "English": "en",
            "Urdu": "ur",
            "Hindi": "hi",
            "Arabic": "ar",
            "French": "fr",
            "German": "de",
            "Spanish": "es",
            "Italian": "it",
            "Portuguese": "pt",
            "Russian": "ru",
            "Chinese (Simplified)": "zh-CN",
            "Chinese (Traditional)": "zh-TW",
            "Japanese": "ja",
            "Korean": "ko",
            "Turkish": "tr",
            "Dutch": "nl",
            "Greek": "el",
            "Polish": "pl",
            "Thai": "th",
            "Vietnamese": "vi",
            "Indonesian": "id",
            "Malay": "ms",
            "Persian": "fa",
            "Bengali": "bn",
            "Punjabi": "pa",
            "Tamil": "ta",
            "Telugu": "te",
            "Gujarati": "gu",
            "Marathi": "mr",
            "Kannada": "kn"
        }

    def get_languages(self):
        return list(self.languages.keys())

    def translate(self, text, source_language, target_language):

        try:

            source = self.languages[source_language]
            target = self.languages[target_language]

            translated = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)

            return translated

        except Exception as e:
            return f"Translation Error:\n{e}"

    def detect_language(self, text):

        try:

            language = GoogleTranslator(
                source="auto",
                target="en"
            ).translate(text)

            return language

        except:
            return "Unknown"

    def language_code(self, language):

        return self.languages.get(language)

    def language_name(self, code):

        for name, value in self.languages.items():

            if value == code:
                return name

        return None

    def total_languages(self):

        return len(self.languages)

    def supported_languages(self):

        return self.languages