import flet as ft

from storage import Storage

from .general import General
from .quick_cast import QuickCast

PROFILE_KEY_PREFIX = "rofl.profiles."
DEFAULT_PROFILE = f"{PROFILE_KEY_PREFIX}default"


class Settings:
    def __init__(self, storage: Storage, page: ft.Page):
        self.storage = storage
        self.page = page
        self.general = General()
        self.quick_cast = QuickCast(self.storage, self.page)

        self.current_profile = DEFAULT_PROFILE

    async def initialize(self):
        if not await self.page.client_storage.contains_key_async(DEFAULT_PROFILE):
            await self.save()

        self.profiles = await self.page.client_storage.get_keys_async(
            PROFILE_KEY_PREFIX
        )
        self.current_profile = self.profiles[0]

        settings = await self.page.client_storage.get_async(self.current_profile)
        self.general = General(**settings["general"])
        self.quick_cast = QuickCast(self.storage, self.page, **settings["quick_cast"])

    @property
    def settings(self):
        return {
            "general": self.general.settings,
            "quick_cast": self.quick_cast.settings,
        }

    async def get_settings(self, profile) -> dict:
        return await self.page.client_storage.get_async(profile) or {}

    async def set_settings(self, profile):
        return await self.page.client_storage.set_async(profile, self.settings)

    async def save(self):
        await self.set_settings(self.current_profile)
