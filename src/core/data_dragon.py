import json
import os

import aiohttp

from constants import CHAMPION_LIST_PATH, CHAPION_IMAGES_DIR, ICON_PATH


class DataDragon:
    @classmethod
    async def download_icon(cls, version):
        if os.path.exists(ICON_PATH):
            return

        url = f"https://ddragon.leagueoflegends.com/cdn/{version}/img/item/4403.png"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as res:
                with open(ICON_PATH, "wb") as f:
                    f.write(await res.content.read())

    @classmethod
    async def download_champion_list(cls, version):
        if os.path.exists(CHAMPION_LIST_PATH):
            with open(CHAMPION_LIST_PATH) as f:
                champion_list = json.load(f)
                if champion_list["version"] == version:
                    return

        url = f"https://ddragon.leagueoflegends.com/cdn/{version}/data/ko_KR/champion.json"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as res:
                champions = await res.json()
                with open(CHAMPION_LIST_PATH, "w") as f:
                    json.dump(champions, f)

    @classmethod
    async def download_champion_images(cls, version, on_progress=None):
        await cls.download_champion_list(version)

        if not os.path.exists(CHAPION_IMAGES_DIR):
            os.makedirs(CHAPION_IMAGES_DIR)

        with open(CHAMPION_LIST_PATH) as f:
            champions = json.load(f)["data"]

        async with aiohttp.ClientSession() as session:
            total = len(champions)
            for progress, champion in enumerate(champions.values(), 1):
                filename = champion["image"]["full"]
                filepath = os.path.join(CHAPION_IMAGES_DIR, filename)

                if not os.path.exists(filepath):
                    url = f"https://ddragon.leagueoflegends.com/cdn/{version}/img/champion/{filename}"
                    async with session.get(url) as res:
                        with open(filepath, "wb") as f:
                            f.write(await res.content.read())

                if on_progress:
                    on_progress("Downloading champion images...", total, progress)
