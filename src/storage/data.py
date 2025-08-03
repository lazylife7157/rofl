import json

from constants import CHAMPION_LIST_PATH


class Data:
    def __init__(self):
        self._champions = []
        self._champions_by_key = {}

        self._load_champions()

    def _normalize_champion_name(self, name: str):
        return name.replace(" ", "")

    def _load_champions(self):
        with open(CHAMPION_LIST_PATH, encoding="utf-8") as f:
            self._champions = [
                {**c, "normalized_name": self._normalize_champion_name(c["name"])}
                for c in sorted(json.load(f)["data"].values(), key=lambda c: c["name"])
            ]
            self._champions_by_key = {c["key"]: c for c in self._champions}

    @property
    def champions(self):
        return self._champions

    @property
    def champions_by_key(self):
        return self._champions_by_key

    def search_champions(self, text: str):
        normalized_text = self._normalize_champion_name(text)

        yield from (
            champion
            for champion in self._champions
            if normalized_text in champion["normalized_name"]
        )
