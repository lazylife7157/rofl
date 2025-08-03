import flet as ft

from constants import DEFAULT_DATA_VERSION
from controls.settings import Settings
from core.data_dragon import DataDragon
from core.lcu import LCU, Event, EventType
from core.lol_settings import LolSettings
from storage import Storage
from tray import create_tray
from utils.logging import logger


class Progress(ft.AlertDialog):
    def __init__(self, page, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.page = page
        self.title_msg = ft.Text(size=16)
        self.title_progress = ft.Text(size=16)
        self.progress_bar = ft.ProgressBar(width=480)

        self.title = ft.Row(
            [self.title_msg, self.title_progress],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )
        self.content = self.progress_bar

    def update_progress(self, msg, total=None, progress=None):
        logger.debug(f"Progress update: {msg}, {progress} / {total}")

        self.title_msg.value = msg

        if total and progress:
            self.title_progress.value = f"({progress} / {total})"
            self.progress_bar.value = progress / total
        else:
            self.title_progress.value = ""
            self.progress_bar.value = None

        self.page.update()


async def main(page: ft.Page):
    page.window.resizable = False
    page.window.frameless = True
    page.window.maximized = True
    page.window.ignore_mouse_events = True
    page.window.always_on_top = True
    page.window.bgcolor = ft.Colors.TRANSPARENT

    page.bgcolor = ft.Colors.TRANSPARENT

    overlay = ft.Container(ft.Text(".", size=1))
    page.add(ft.SafeArea(overlay))

    progress = Progress(page)
    page.open(progress)

    progress.update_progress("Download icon image...")
    await DataDragon.download_icon(DEFAULT_DATA_VERSION)

    await DataDragon.download_champion_images(
        DEFAULT_DATA_VERSION, on_progress=progress.update_progress
    )

    progress.update_progress("Initializing storage...")
    await Storage.initialize(page)

    progress.update_progress("Initializing LCU...")
    lcu = LCU(page)
    await lcu.initialize()

    progress.update_progress("Creating settings control...")
    settings = Settings(
        page=page,
        modal=True,
        title=ft.Text("ROFL"),
        actions_alignment=ft.MainAxisAlignment.END,
    )

    def exit(e):
        page.window.close()

    progress.update_progress("Creating tray...")
    create_tray(settings.show, exit)

    progress.update_progress("Connecting to LCU server...")
    page.run_task(lcu.run_ws_client)
    lcu.add_ws_event_handler(
        EventType.Create,
        Event.CurrentChampion,
        LolSettings.update_quick_cast,
    )
    await lcu.subscribe(Event.CurrentChampion)

    progress.update_progress("Done")
    page.close(progress)
    settings.show(None)


ft.app(main)
