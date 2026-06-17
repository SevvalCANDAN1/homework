import logging
from deep_translator import GoogleTranslator

logger = logging.getLogger(__name__)

class TranslationService:
    def __init__(self):
        # Initialize GoogleTranslator for English to Turkish translation
        self.translator = GoogleTranslator(source='en', target='tr')

    def translate_word(self, word: str) -> str:
        """
        Translates a single English word into Turkish.
        If translation fails, logs the error and returns an empty string or placeholder.
        """
        try:
            cleaned_word = word.strip()
            if not cleaned_word:
                return ""
            translated = self.translator.translate(cleaned_word)
            return translated if translated else ""
        except Exception as e:
            logger.error(f"Error translating word '{word}': {e}")
            return f"[Çeviri Hatası: {str(e)}]"

translation_service = TranslationService()
