import os
from functools import partial

import flet as ft

from constants import CHAPION_IMAGES_DIR
from storage import Storage

CHECK_BOX_VALUE = {"": None, "true": True, "false": False}


class ChampionImage(ft.Image):
    def __init__(self, champion_key, *args, **kwargs):
        super().__init__(*args, **kwargs)

        champion = Storage.instance().data.champions_by_key.get(champion_key)
        if champion is not None:
            self.src = os.path.join(CHAPION_IMAGES_DIR, champion["image"]["full"])


class QuickBind(ft.Row):
    def __init__(self, champion_key, champion_name, *args, **kwargs):
        super().__init__(*args, **kwargs)

        st = Storage.instance()
        quick_cast = st.settings.quick_cast
        quick_binds = quick_cast.quick_binds.get(champion_key, {})

        if champion_key == quick_cast.DEFAULT_KEY:
            leading = ft.Text("", width=32)
        else:
            leading = ChampionImage(champion_key)

        self.controls = [
            leading,
            ft.Text(
                champion_name,
                color=ft.Colors.WHITE70,
                expand=True,
            ),
            *(
                ft.Checkbox(
                    label=key,
                    tristate=True,
                    value=quick_binds.get(key),
                    on_change=partial(
                        self.on_change_quick_binds, champion_key=champion_key, key=key
                    ),
                )
                for key in "QWER"
            ),
        ]

    @staticmethod
    def on_change_quick_binds(e, champion_key, key):
        use_quick_cast = CHECK_BOX_VALUE[e.data]
        quick_binds = Storage.instance().settings.quick_cast.quick_binds

        if champion_key not in quick_binds:
            quick_binds[champion_key] = {}

        if use_quick_cast is None and key in quick_binds[champion_key]:
            del quick_binds[champion_key][key]
        else:
            quick_binds[champion_key][key] = use_quick_cast


class QuickCast(ft.Container):
    ROW_HEIGHT = 32
    PAD_SIZE = 16

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        st = Storage.instance()

        self.search = ft.TextField(
            label="Search", icon=ft.Icons.SEARCH, on_change=self.update_champions
        )

        self.champions_list = ft.ListView(
            padding=ft.padding.symmetric(horizontal=self.PAD_SIZE), expand=True
        )

        self.default = ft.ListView(
            [
                QuickBind(
                    st.settings.quick_cast.DEFAULT_KEY,
                    st.settings.quick_cast.DEFAULT_NAME,
                )
            ],
            padding=ft.padding.symmetric(horizontal=self.PAD_SIZE),
        )

        self.content = ft.Column(
            [self.search, self.default, self.champions_list], expand=True
        )

        self.update_champions(None)

    def update_champions(self, e):
        filtered_champions = Storage.instance().data.search_champions(self.search.value)

        self.champions_list.controls.clear()

        for champion in filtered_champions:
            row = QuickBind(
                champion["key"], champion["name"], height=self.ROW_HEIGHT, expand=True
            )
            self.champions_list.controls.append(row)

        if self.page:
            self.update()
