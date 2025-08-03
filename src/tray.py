import pystray
from PIL import Image

from constants import ICON_PATH


def create_tray(show, exit):
    image = Image.open(ICON_PATH)

    icon = pystray.Icon(
        "ROFL",
        icon=image,
        menu=pystray.Menu(
            pystray.MenuItem("Settings", show), pystray.MenuItem("Exit", exit)
        ),
    )

    icon.run_detached()
