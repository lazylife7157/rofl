import flet as ft

from utils.singleton import Singleton


class Storage(Singleton):
    def __init__(self, page: ft.Page):
        from .data import Data
        from .settings import Settings

        self.data = Data()
        self.settings = Settings(self, page)

    @classmethod
    async def initialize(cls, *args, **kwargs):
        await super().initialize(*args, **kwargs)
        await cls.instance().settings.initialize()
