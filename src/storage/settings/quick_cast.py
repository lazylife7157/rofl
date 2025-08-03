import flet as ft

from storage import Storage


class QuickCast:
    STORAGE_KEY = "QUICK_CAST"
    DEFAULT_KEY = "default"
    DEFAULT_NAME = "기본 설정"
    DEFAULT_QUICK_BINDS = {DEFAULT_KEY: {key: False for key in "QWER"}}

    def __init__(
        self, storage: Storage, page: ft.Page, quick_binds: dict = DEFAULT_QUICK_BINDS
    ):
        self.storage = storage
        self.page = page
        self.quick_binds = quick_binds

    @property
    def settings(self):
        return {"quick_binds": self.quick_binds}
