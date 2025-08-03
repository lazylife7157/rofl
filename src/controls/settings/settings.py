from collections import OrderedDict

import flet as ft

from storage import Storage

from .general import General
from .quick_cast import QuickCast


class Settings(ft.AlertDialog):
    def __init__(self, page: ft.Page, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.page = page

        self.actions = [
            ft.TextButton("Save", on_click=self.save),
            ft.TextButton("Cancel", on_click=self.hide),
        ]

        self.settings: OrderedDict[str, ft.Control] = OrderedDict(
            [
                ("General", General(padding=ft.padding.symmetric(vertical=16))),
                ("QuickCast", QuickCast(padding=ft.padding.symmetric(vertical=16))),
            ]
        )

        st = Storage.instance()

        self.profiles = ft.Dropdown(
            value=st.settings.current_profile,
            options=[
                ft.DropdownOption(key=p, text=p.split(".")[-1])
                for p in st.settings.profiles
            ],
            on_change=self.on_change_profile,
        )

        self.tabs = ft.Tabs(
            [
                ft.Tab(text=text, content=content)
                for text, content in self.settings.items()
            ],
            expand=True,
            animation_duration=0,
        )

        self.content = ft.Column([self.profiles, self.tabs], width=640)

    def show(self, e):
        self.page.window.maximized = True
        self.page.window.ignore_mouse_events = False
        self.page.update()
        self.page.open(self)

    def hide(self, e):
        self.page.window.maximized = True
        self.page.window.ignore_mouse_events = True
        self.page.update()
        self.page.close(self)

    async def save(self, e):
        await Storage.instance().settings.save()
        self.hide(None)

    def on_change_profile(self, e):
        Storage.instance().settings.current_profile = e.data
