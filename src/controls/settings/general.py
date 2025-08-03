import flet as ft

from storage import Storage


class General(ft.Container):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.lol_dir = ft.TextField(
            label="LoL path",
            value=Storage.instance().settings.general.lol_dir,
            on_change=self.on_change_lol_dir,
        )

        self.content = ft.Column([self.lol_dir])

    def on_change_lol_dir(self, e):
        Storage.instance().settings.general.lol_dir = e.data
