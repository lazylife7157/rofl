import os

APP_STORAGE_DATA = os.getenv("FLET_APP_STORAGE_DATA")
APP_STORAGE_TEMP = os.getenv("FLET_APP_STORAGE_TEMP")

CA_FILE_PATH = os.path.join(APP_STORAGE_DATA, "riotgames.pem")
ICON_PATH = os.path.join(APP_STORAGE_DATA, "icon.png")
CHAMPION_LIST_PATH = os.path.join(APP_STORAGE_DATA, "champion.json")
CHAPION_IMAGES_DIR = os.path.join(APP_STORAGE_DATA, "champions")

DEFAULT_DATA_VERSION = "15.15.1"
