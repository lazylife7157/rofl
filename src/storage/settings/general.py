import os

DEFAULT_LOL_DIR = os.path.join("C:\\", "Riot Games", "League of Legends")


class General:
    def __init__(self, lol_dir=DEFAULT_LOL_DIR):
        self.lol_dir = lol_dir

    @property
    def settings(self):
        return {"lol_dir": self.lol_dir}

    @property
    def lockfile_path(self):
        return os.path.join(self.lol_dir, "lockfile")

    @property
    def config_dir(self):
        return os.path.join(self.lol_dir, "Config")

    @property
    def input_path(self):
        return os.path.join(self.config_dir, "input.ini")

    @property
    def persisted_settings_path(self):
        return os.path.join(self.config_dir, "PersistedSettings.json")
