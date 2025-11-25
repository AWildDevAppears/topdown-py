import tomllib
from os.path import join


class _Strings:
    def __init__(self):
        self._language: str = "en"

    def set_language(self, lang: str):
        self._language = lang

    def get_string(self, key: str):
        strings = self._load_strings()

        if not strings[key]:
            return "NOT_FOUND"

        return strings[key]

    # PRIVATE

    def _load_strings(self) -> dict[str, str]:
        # TODO: Replace en with a language toggle
        with open(join("data", "strings", "strings.en.toml"), "rb") as file:
            return tomllib.load(file)


strings = _Strings()
