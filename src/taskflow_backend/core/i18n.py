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

            with file_path.open(
                "r",
                encoding="utf-8",
            ) as file:
                self.translations[language.value] = json.load(file)

    def translate(
        self,
        key: str,
        language: Language,
    ) -> str:
        language_translations = self.translations.get(
            language.value,
            {},
        )

        return language_translations.get(key, key)