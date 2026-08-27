import json
from pathlib import Path

from taskflow_backend.core.enums.language import Language

class TranslationService:
    def __init__(self) -> None:
        self.translations: dict[str, dict[str, str]] = {}
        self._load_translations()

    def _load_translations(self) -> None:
        locales_path = (
            Path(__file__).resolve().parent.parent / "locales"
        )

        for language in Language:
            file_path = locales_path / f"{language.value}.json"

            if file_path.exists():
                try:
                    with file_path.open(
                        "r",
                        encoding="utf-8",
                    ) as file:
                        self.translations[language.value] = json.load(file)
                except Exception:
                    self.translations[language.value] = {}
            else:
                self.translations[language.value] = {}

    def translate(
        self,
        key: str,
        language: Language = Language.EN,
    ) -> str:
        language_translations = self.translations.get(
            language.value,
            {},
        )

        translated = language_translations.get(key)
        if translated:
            return translated

        # Fallback to EN if translation not found in requested language
        en_translations = self.translations.get(Language.EN.value, {})
        return en_translations.get(key, key)